"""
Legacy entry point for map–reduce summarization.

Prefer: ``from news_research import summarize_texts`` with ``src`` on ``PYTHONPATH``
or an editable install (see ``pyproject.toml``).
"""

from __future__ import annotations

import sys
from pathlib import Path

_SRC = Path(__file__).resolve().parent / "src"
if _SRC.is_dir() and str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

from news_research.summarization.map_reduce_chain import summarize, summarize_texts

__all__ = ["summarize", "summarize_texts"]
