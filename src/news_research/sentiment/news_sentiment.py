"""VADER + NLTK preprocessing pipeline for short news-style text."""

from __future__ import annotations

import re
import time
from typing import Any

import nltk
import pandas as pd
from nltk.stem import WordNetLemmatizer
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

try:
    from nltk import pos_tag
    from nltk.corpus import stopwords, wordnet
    from nltk.tokenize import word_tokenize
except LookupError:
    nltk.download("averaged_perceptron_tagger")
    nltk.download("punkt")
    nltk.download("wordnet")
    nltk.download("stopwords")
    from nltk import pos_tag
    from nltk.corpus import stopwords, wordnet
    from nltk.tokenize import word_tokenize


class NewsSentimentAnalyzer:
    """Clean, tokenize, lemmatize, then score headline+body with VADER compound."""

    def __init__(self) -> None:
        self._pos_dict = {
            "J": wordnet.ADJ,
            "V": wordnet.VERB,
            "N": wordnet.NOUN,
            "R": wordnet.ADV,
        }
        self._analyzer = SentimentIntensityAnalyzer()
        self._wordnet_lemmatizer = WordNetLemmatizer()

    def load_csv(self, csv_file: str, load: int) -> pd.DataFrame:
        columns_to_load = ["title", "text", "sentiment", "sentimentscore"]
        df_total = pd.read_csv(csv_file, usecols=columns_to_load, encoding="utf-8")
        return df_total.sample(n=load, random_state=1)

    def load_text(self, title: str, text: str) -> pd.DataFrame:
        return pd.DataFrame({"text": [text], "title": [title]})

    def clean(self, text: str) -> str:
        return re.sub("[^A-Za-z]+", " ", str(text))

    def token_stop_pos(self, text: str) -> list[tuple[str, Any]]:
        tags = pos_tag(word_tokenize(text))
        out: list[tuple[str, Any]] = []
        for word, tag in tags:
            if word.lower() not in set(stopwords.words("english")):
                out.append((word, self._pos_dict.get(tag[0])))
        return out

    def lemmatize(self, pos_data: list[tuple[str, Any]]) -> str:
        parts: list[str] = []
        for word, pos in pos_data:
            if not pos:
                parts.append(word)
            else:
                parts.append(self._wordnet_lemmatizer.lemmatize(word, pos=pos))
        return " ".join(parts)

    def vader_compound(self, review: str) -> float:
        return self._analyzer.polarity_scores(review)["compound"]

    @staticmethod
    def label_from_compound(compound: float) -> str:
        if compound >= 0.5:
            return "Positive"
        if compound < 0:
            return "Negative"
        return "Neutral"

    def process_news(self, df: pd.DataFrame) -> pd.DataFrame:
        df = df.copy()
        df["sentence combined"] = df["text"] + " " + df["title"]
        df["Cleaned text"] = df["sentence combined"].apply(self.clean)
        df["POS tagged"] = df["Cleaned text"].apply(self.token_stop_pos)
        df["Lemma"] = df["POS tagged"].apply(self.lemmatize)
        df["Sentiment Score"] = df["Lemma"].apply(self.vader_compound)
        df["Analysis text"] = df["Sentiment Score"].apply(self.label_from_compound)
        return df


if __name__ == "__main__":
    instance = NewsSentimentAnalyzer()
    t0 = time.time()
    sample = instance.load_text("increment", "I am angry on my friend")
    print(instance.process_news(sample).head())
    print(time.time() - t0)
