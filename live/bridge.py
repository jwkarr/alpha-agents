"""NinjaTrader 8 bridge — file-based communication with NT8 for order execution.

Architecture: Python writes JSON order files to a shared directory. A NinjaScript
strategy (ARGUSListener.cs) running inside NT8 watches the directory, reads the
orders, and executes them. Fill confirmations are written back as status files.

This is the simplest possible bridge — no sockets, no DLLs, no API keys. It works
on any NT8 connection (Rithmic, Tradovate, Sim).

Directory structure:
  live/bridge_io/
    orders/        <- Python writes order JSONs here
    status/        <- NT8 writes fill/status JSONs here
    positions/     <- NT8 writes position snapshots here
    logs/          <- Both sides write logs here
"""
from __future__ import annotations

import json
import os
import time
import uuid
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path
from typing import Optional

# Default bridge directory (override in config)
BRIDGE_DIR = Path(__file__).parent / "bridge_io"


def init_bridge(bridge_dir: Path = BRIDGE_DIR) -> Path:
    """Create the bridge directory structure."""
    for sub in ["orders", "status", "positions", "logs"]:
        (bridge_dir / sub).mkdir(parents=True, exist_ok=True)
    return bridge_dir


# ---------------------------------------------------------------------------
# Order types
# ---------------------------------------------------------------------------
@dataclass
class Order:
    """An order to be sent to NT8."""
    order_id: str
    action: str           # BUY, SELL, FLATTEN
    instrument: str       # NT8 instrument name (e.g., "NQ 03-27")
    quantity: int = 1
    order_type: str = "MARKET"  # MARKET, LIMIT, STOP
    price: float = 0.0    # for LIMIT/STOP orders
    strategy: str = ""    # which strategy generated this
    account: str = ""     # which account to route to
    timestamp: str = ""

    def __post_init__(self):
        if not self.order_id:
            self.order_id = str(uuid.uuid4())[:8]
        if not self.timestamp:
            self.timestamp = datetime.now().isoformat()


@dataclass
class OrderStatus:
    """Fill/status confirmation from NT8."""
    order_id: str
    status: str           # FILLED, REJECTED, CANCELLED, PENDING
    fill_price: float = 0.0
    fill_time: str = ""
    message: str = ""


@dataclass
class Position:
    """Current position snapshot from NT8."""
    instrument: str
    quantity: int         # positive = long, negative = short, 0 = flat
    avg_entry: float = 0.0
    unrealized_pnl: float = 0.0
    realized_pnl: float = 0.0
    account: str = ""
    timestamp: str = ""


# ---------------------------------------------------------------------------
# Bridge I/O
# ---------------------------------------------------------------------------
class NTBridge:
    """File-based bridge to NinjaTrader 8."""

    def __init__(self, bridge_dir: Path = BRIDGE_DIR):
        self.bridge_dir = bridge_dir
        self.orders_dir = bridge_dir / "orders"
        self.status_dir = bridge_dir / "status"
        self.positions_dir = bridge_dir / "positions"
        self.logs_dir = bridge_dir / "logs"
        init_bridge(bridge_dir)
        self._pending_orders: dict[str, Order] = {}

    def send_order(self, order: Order) -> str:
        """Write an order JSON for NT8 to pick up. Returns the order_id."""
        filepath = self.orders_dir / f"{order.order_id}.json"
        with open(filepath, "w") as f:
            json.dump(asdict(order), f, indent=2)
        self._pending_orders[order.order_id] = order
        self._log(f"ORDER SENT: {order.action} {order.quantity} {order.instrument} "
                  f"[{order.strategy}] id={order.order_id}")
        return order.order_id

    def buy(self, instrument: str, quantity: int = 1, strategy: str = "",
            account: str = "", order_type: str = "MARKET", price: float = 0) -> str:
        """Send a buy order."""
        order = Order(
            order_id="", action="BUY", instrument=instrument,
            quantity=quantity, order_type=order_type, price=price,
            strategy=strategy, account=account,
        )
        return self.send_order(order)

    def sell(self, instrument: str, quantity: int = 1, strategy: str = "",
             account: str = "", order_type: str = "MARKET", price: float = 0) -> str:
        """Send a sell order."""
        order = Order(
            order_id="", action="SELL", instrument=instrument,
            quantity=quantity, order_type=order_type, price=price,
            strategy=strategy, account=account,
        )
        return self.send_order(order)

    def flatten(self, instrument: str, account: str = "") -> str:
        """Flatten all positions on an instrument."""
        order = Order(
            order_id="", action="FLATTEN", instrument=instrument,
            quantity=0, strategy="risk_manager", account=account,
        )
        return self.send_order(order)

    def flatten_all(self, account: str = "") -> list[str]:
        """Flatten ALL positions on all instruments."""
        positions = self.read_positions()
        order_ids = []
        for pos in positions:
            if pos.quantity != 0:
                oid = self.flatten(pos.instrument, account=account or pos.account)
                order_ids.append(oid)
        if not positions:
            # Send a generic flatten-all even if no positions file exists
            oid = self.flatten("ALL", account=account)
            order_ids.append(oid)
        self._log(f"FLATTEN ALL: {len(order_ids)} instruments")
        return order_ids

    def read_status(self, order_id: str, timeout: float = 5.0) -> Optional[OrderStatus]:
        """Read fill/status for an order. Polls for up to timeout seconds."""
        filepath = self.status_dir / f"{order_id}.json"
        start = time.time()
        while time.time() - start < timeout:
            if filepath.exists():
                try:
                    data = json.load(open(filepath))
                    return OrderStatus(**data)
                except Exception:
                    pass
            time.sleep(0.1)
        return None

    def read_positions(self) -> list[Position]:
        """Read the latest position snapshot from NT8."""
        positions = []
        for f in sorted(self.positions_dir.glob("*.json"), reverse=True):
            try:
                data = json.load(open(f))
                if isinstance(data, list):
                    for p in data:
                        positions.append(Position(**p))
                else:
                    positions.append(Position(**data))
                break  # only read the latest file
            except Exception:
                continue
        return positions

    def get_position(self, instrument: str) -> Optional[Position]:
        """Get current position for a specific instrument."""
        for pos in self.read_positions():
            if pos.instrument == instrument or instrument in pos.instrument:
                return pos
        return None

    def cleanup_old_files(self, max_age_hours: int = 24):
        """Remove order/status files older than max_age_hours."""
        cutoff = time.time() - max_age_hours * 3600
        for subdir in [self.orders_dir, self.status_dir]:
            for f in subdir.glob("*.json"):
                if f.stat().st_mtime < cutoff:
                    f.unlink()

    def _log(self, message: str):
        """Write to bridge log."""
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_line = f"[{ts}] {message}\n"
        log_file = self.logs_dir / f"{datetime.now().strftime('%Y-%m-%d')}.log"
        with open(log_file, "a") as f:
            f.write(log_line)
        print(log_line.strip())


# ---------------------------------------------------------------------------
# Simulated bridge for paper trading (no NT8 needed)
# ---------------------------------------------------------------------------
class SimBridge(NTBridge):
    """Simulated bridge that fills orders instantly at current price.
    Use for paper trading without NinjaTrader running."""

    def __init__(self, bridge_dir: Path = BRIDGE_DIR):
        super().__init__(bridge_dir)
        self._positions: dict[str, Position] = {}
        self._daily_pnl: float = 0.0
        self._trade_count: int = 0

    def send_order(self, order: Order) -> str:
        """Simulate an instant fill."""
        filepath = self.orders_dir / f"{order.order_id}.json"
        with open(filepath, "w") as f:
            json.dump(asdict(order), f, indent=2)

        self._log(f"SIM ORDER: {order.action} {order.quantity} {order.instrument} "
                  f"[{order.strategy}]")

        # Simulate fill
        if order.action == "FLATTEN":
            pos = self._positions.get(order.instrument)
            if pos and pos.quantity != 0:
                pos.quantity = 0
                self._log(f"SIM FLAT: {order.instrument}")
        elif order.action == "BUY":
            pos = self._positions.get(order.instrument, Position(instrument=order.instrument, quantity=0))
            pos.quantity += order.quantity
            self._positions[order.instrument] = pos
            self._trade_count += 1
        elif order.action == "SELL":
            pos = self._positions.get(order.instrument, Position(instrument=order.instrument, quantity=0))
            pos.quantity -= order.quantity
            self._positions[order.instrument] = pos
            self._trade_count += 1

        # Write status
        status = OrderStatus(
            order_id=order.order_id,
            status="FILLED",
            fill_price=order.price,
            fill_time=datetime.now().isoformat(),
        )
        status_file = self.status_dir / f"{order.order_id}.json"
        with open(status_file, "w") as f:
            json.dump(asdict(status), f, indent=2)

        # Write position snapshot
        self._write_positions()

        return order.order_id

    def read_positions(self) -> list[Position]:
        return list(self._positions.values())

    def _write_positions(self):
        """Write current positions to file."""
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        filepath = self.positions_dir / f"positions_{ts}.json"
        data = [asdict(p) for p in self._positions.values()]
        with open(filepath, "w") as f:
            json.dump(data, f, indent=2)
