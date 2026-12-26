"""Load the business documents and search them.

For now search is plain keyword matching. Embeddings and pgvector
come later, once Docker is set up. The chunk shape stays the same,
so swapping the search part should not change the API.
"""

import re
from dataclasses import dataclass
from pathlib import Path

MAX_CHUNK_CHARS = 800

# Small stopword list so common words do not dominate the score.
STOPWORDS = {
    "apa", "apakah", "yang", "dan", "di", "ke", "dari", "untuk",
    "berapa", "bisa", "ada", "ini", "itu", "saya", "mau", "tolong",
    "the", "a", "an", "is", "are", "how", "much", "what", "can",
}


@dataclass
class Chunk:
    source: str
    heading: str
    text: str


def split_markdown(text: str, source: str) -> list[Chunk]:
    """Split one markdown file into chunks, one per heading section.

    Long sections get cut at paragraph borders so a chunk stays
    around MAX_CHUNK_CHARS.
    """

    chunks: list[Chunk] = []
    heading = ""
    lines: list[str] = []

    def flush() -> None:
        body = "\n".join(lines).strip()
        if not body:
            return
        for part in _split_long(body):
            chunks.append(Chunk(source=source, heading=heading, text=part))

    for line in text.splitlines():
        if line.startswith("#"):
            flush()
            lines = []
            heading = line.lstrip("#").strip()
        else:
            lines.append(line)
    flush()
    return chunks


def _split_long(body: str) -> list[str]:
    if len(body) <= MAX_CHUNK_CHARS:
        return [body]
    parts: list[str] = []
    current = ""
    for paragraph in body.split("\n\n"):
        candidate = f"{current}\n\n{paragraph}".strip()
        if current and len(candidate) > MAX_CHUNK_CHARS:
            parts.append(current)
            current = paragraph
        else:
            current = candidate
    if current:
        parts.append(current)
    return parts


def load_documents(folder: Path) -> list[Chunk]:
    """Read every .md file in the folder, in filename order."""

    chunks: list[Chunk] = []
    if not folder.is_dir():
        return chunks
    for path in sorted(folder.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        chunks.extend(split_markdown(text, source=path.name))
    return chunks


def _tokens(text: str) -> list[str]:
    return [
        token
        for token in re.findall(r"[a-z0-9]+", text.lower())
        if token not in STOPWORDS
    ]


def search(chunks: list[Chunk], query: str, limit: int = 3) -> list[dict]:
    """Rank chunks by how many query words they contain.

    Words in the heading count double, since a heading match usually
    means the section is about that topic.
    """

    query_tokens = set(_tokens(query))
    if not query_tokens:
        return []

    scored = []
    for chunk in chunks:
        heading_tokens = set(_tokens(chunk.heading))
        body_tokens = _tokens(chunk.text)
        score = sum(2 for token in query_tokens if token in heading_tokens)
        score += sum(body_tokens.count(token) for token in query_tokens)
        matched = query_tokens & (heading_tokens | set(body_tokens))
        if score > 0:
            scored.append((score, chunk, matched))

    scored.sort(key=lambda item: item[0], reverse=True)
    return [
        {
            "source": chunk.source,
            "heading": chunk.heading,
            "text": chunk.text,
            "score": score,
            "matched": sorted(matched),
            "query_words": len(query_tokens),
        }
        for score, chunk, matched in scored[:limit]
    ]
