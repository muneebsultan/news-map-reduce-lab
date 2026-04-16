"""News research utilities: multi-document summarization and sentiment scoring."""

from .summarization.map_reduce_chain import summarize_texts
from .sentiment.news_sentiment import NewsSentimentAnalyzer

__all__ = ["summarize_texts", "NewsSentimentAnalyzer"]
