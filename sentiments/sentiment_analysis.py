"""Compatibility wrapper; implementation lives in ``src/news_research``."""

from __future__ import annotations

import sys
from pathlib import Path

_SRC = Path(__file__).resolve().parents[1] / "src"
if _SRC.is_dir() and str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

from news_research.sentiment.news_sentiment import NewsSentimentAnalyzer

# Historical class name used in notebooks and scripts
sentiment_Analysis_news = NewsSentimentAnalyzer

__all__ = ["NewsSentimentAnalyzer", "sentiment_Analysis_news"]


if __name__ == "__main__":
    import os
    import time

    main_path = os.getcwd()
    instance = sentiment_Analysis_news()
    start_time = time.time()
    text = "I am angry on my friend"
    title = "increment"
    df = instance.load_text(title, text)
    df_answer = instance.process_news(df)
    print(df_answer.head())
    print(time.time() - start_time)
