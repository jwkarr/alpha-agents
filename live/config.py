"""Live trading configuration — instruments, strategies, accounts, risk limits."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Optional

# ---------------------------------------------------------------------------
# Instruments
# ---------------------------------------------------------------------------
@dataclass
class Instrument:
    symbol: str           # NT8 symbol (e.g., "NQ 03-27")
    root: str             # root for data files ("NQ")
    tick_size: float      # minimum price increment
    tick_value: float     # dollar value per tick
    point_value: float    # dollar value per point
    exchange: str         # CME, COMEX, etc.
    rth_open: str = "09:30"   # ET
    rth_close: str = "16:00"  # ET
    flatten_by: str = "15:50" # flatten 10 min before close

INSTRUMENTS = {
    "NQ": Instrument(
        symbol="NQ 03-27", root="NQ",
        tick_size=0.25, tick_value=5.00, point_value=20.0,
        exchange="CME",
    ),
    "MNQ": Instrument(
        symbol="MNQ 03-27", root="MNQ",
        tick_size=0.25, tick_value=0.50, point_value=2.0,
        exchange="CME",
    ),
    "ES": Instrument(
        symbol="ES 03-27", root="ES",
        tick_size=0.25, tick_value=12.50, point_value=50.0,
        exchange="CME",
    ),
    "GC": Instrument(
        symbol="GC 02-27", root="GC",
        tick_size=0.10, tick_value=10.0, point_value=100.0,
        exchange="COMEX",
        rth_open="08:20", rth_close="13:30",
        flatten_by="13:20",
    ),
    "MGC": Instrument(
        symbol="MGC 02-27", root="MGC",
        tick_size=0.10, tick_value=1.0, point_value=10.0,
        exchange="COMEX",
        rth_open="08:20", rth_close="13:30",
        flatten_by="13:20",
    ),
    "RTY": Instrument(
        symbol="RTY 03-27", root="RTY",
        tick_size=0.10, tick_value=5.0, point_value=50.0,
        exchange="CME",
    ),
    "CL": Instrument(
        symbol="CL 02-27", root="CL",
        tick_size=0.01, tick_value=10.0, point_value=1000.0,
        exchange="NYMEX",
    ),
}


# ---------------------------------------------------------------------------
# Strategy assignments
# ---------------------------------------------------------------------------
@dataclass
class StrategyConfig:
    name: str             # strategy module name
    instrument: str       # instrument root (NQ, GC, RTY)
    params: dict = field(default_factory=dict)
    max_contracts: int = 1
    supervisor_grade: float = 0.0  # 0 = no supervisor, 3.5+ = supervised
    enabled: bool = True

# The 8-strategy portfolio
STRATEGIES = [
    # NQ strategies
    StrategyConfig("opening_drive", "NQ", max_contracts=1),
    StrategyConfig("pivot_bounce", "NQ", max_contracts=1),
    StrategyConfig("first30_last30", "NQ",
                   params={"signal_minutes": 15, "entry_minutes_before_close": 60},
                   max_contracts=1),
    StrategyConfig("orb_breakout", "NQ", max_contracts=1, supervisor_grade=3.5),
    StrategyConfig("vwap_bounce", "NQ", max_contracts=1),
    # GC strategies
    StrategyConfig("day_of_week", "GC", max_contracts=1),
    StrategyConfig("turn_of_month_intraday", "GC", max_contracts=1),
    # RTY strategies
    StrategyConfig("gap_fill", "RTY", max_contracts=1),
]


# ---------------------------------------------------------------------------
# Account / risk configuration
# ---------------------------------------------------------------------------
@dataclass
class AccountConfig:
    name: str
    firm: str
    size: int
    max_drawdown: float
    daily_loss_limit: float = 0
    flatten_time: str = "15:50"  # ET — 10 min before most firm cutoffs
    max_contracts_per_instrument: int = 2
    paper: bool = True  # True = sim, False = live

ACCOUNTS = [
    AccountConfig(
        name="sim_paper",
        firm="NinjaTrader Sim",
        size=100_000,
        max_drawdown=5_000,
        paper=True,
    ),
]

# Add prop firm accounts when ready:
# AccountConfig("bulenox_50k", "Bulenox", 50000, 2500, flatten_time="15:49"),
# AccountConfig("tradeify_50k", "Tradeify", 50000, 2000, daily_loss_limit=1250, flatten_time="16:35"),


# ---------------------------------------------------------------------------
# Risk limits
# ---------------------------------------------------------------------------
@dataclass
class RiskLimits:
    max_daily_loss_pct: float = 2.0        # % of account
    max_position_per_instrument: int = 2    # contracts
    max_total_positions: int = 5            # across all instruments
    max_trades_per_day: int = 20            # across all strategies
    flatten_minutes_before_close: int = 10  # safety margin

RISK = RiskLimits()
