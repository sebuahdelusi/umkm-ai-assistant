"""Answer a customer message from the documents.

This is the mock mode: no LLM call, the answer is the best matching
document section quoted back with its source. When a real provider
is wired up, it gets the same retrieved chunks and has to answer
from them only. If nothing matches, we say so and hand off to the
admin instead of making something up.
"""

from app.documents import Chunk, search

GREETINGS = {"halo", "hai", "hello", "hi", "permisi", "pagi", "siang",
             "sore", "malam", "assalamualaikum"}

# Below this score the match is too weak to answer from.
MIN_SCORE = 3


def answer_question(chunks: list[Chunk], message: str) -> dict:
    words = {word.strip(".,!?").lower() for word in message.split()}
    if words and words <= GREETINGS:
        return {
            "answer": (
                "Halo, selamat datang di Bengkel Berkah Motor. "
                "Silakan tanya soal layanan, harga, jam buka, "
                "garansi, atau cara booking."
            ),
            "sources": [],
            "handoff": False,
        }

    results = search(chunks, message, limit=3)
    # A strong score from one common word is not enough. "servis
    # pesawat" matches "servis" everywhere, but the documents say
    # nothing about planes, so at least half the question words
    # have to appear in the chunk.
    results = [
        r for r in results
        if r["score"] >= MIN_SCORE
        and len(r["matched"]) * 2 >= r["query_words"]
    ]
    if not results:
        return {
            "answer": (
                "Maaf, saya belum menemukan info itu di dokumen "
                "bengkel. Saya teruskan ke admin ya, nanti dibalas "
                "langsung oleh admin."
            ),
            "sources": [],
            "handoff": True,
        }

    top = results[0]
    answer = (
        f"Berdasarkan dokumen kami ({top['heading']}):\n\n{top['text']}"
    )
    sources = [
        {"source": r["source"], "heading": r["heading"]}
        for r in results
    ]
    return {"answer": answer, "sources": sources, "handoff": False}
