"""Map–reduce style summarization over multiple text chunks (LangChain)."""

from __future__ import annotations

import os
from typing import Iterable, Sequence

from langchain_core.documents import Document

from .prompts import NEWS_SECTOR_SUMMARY_PROMPT


def _require_openai_key() -> str:
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        raise ValueError(
            "OPENAI_API_KEY is not set. Add it to your environment or a .env file "
            "(never commit real keys)."
        )
    return key


def _build_map_reduce_chain(verbose: bool = True):
    _require_openai_key()
    try:
        from langchain.chains.question_answering import load_qa_chain
        from langchain_community.llms import OpenAI
    except ImportError as exc:  # pragma: no cover - import surface varies by version
        raise ImportError(
            "Install langchain, langchain-community, and langchain-core "
            "(see requirements.txt)."
        ) from exc

    llm = OpenAI(temperature=0)
    return load_qa_chain(llm, chain_type="map_reduce", verbose=verbose)


def summarize_texts(
    texts: Sequence[str],
    *,
    query: str | None = None,
    verbose: bool = True,
) -> str:
    """
    Run map–reduce QA summarization over the given text segments.

    Parameters
    ----------
    texts
        Raw strings (e.g. article bodies or chunk texts) to summarize jointly.
    query
        Optional override for the analyst prompt. Defaults to ``NEWS_SECTOR_SUMMARY_PROMPT``.
    verbose
        Passed through to LangChain for chain logging.
    """
    if not texts:
        raise ValueError("texts must contain at least one non-empty string.")

    q = query if query is not None else NEWS_SECTOR_SUMMARY_PROMPT
    documents = [Document(page_content=t) for t in texts]
    chain = _build_map_reduce_chain(verbose=verbose)
    return chain.run(input_documents=documents, question=q)


# Backward-compatible alias for scripts that used the old function name
def summarize(summarize_list: Iterable[str], **kwargs) -> str:
    return summarize_texts(list(summarize_list), **kwargs)
