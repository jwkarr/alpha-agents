"""Make the toolkit ``scripts/`` dir importable so tests can ``import indicators``
and ``from backtest import simulate`` exactly as the strategies/engine do."""
import sys
from pathlib import Path

_SCRIPTS_DIR = str(Path(__file__).resolve().parent.parent)
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)
