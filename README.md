# UMKM AI Assistant

A chatbot for small businesses that answers from the business's own
documents. If a customer asks about a price or opening hours, the bot
answers from the price list and info the admin put in, and shows where
the answer came from. If the answer is not in the documents, it does
not make one up. It passes the chat to the admin instead.

For the demo I'm using a fictional motorbike workshop, Bengkel Berkah
Motor in Yogyakarta. The documents are in `data/contoh-bengkel/`:
profile, services and prices, opening hours, warranty, how to book,
and an FAQ. The name, address, and prices are all made up.

Later on customers should also be able to book through the chat, with
the booking showing up in an admin dashboard. That part is not built
yet.

## Stack

- Next.js for the frontend and dashboard
- FastAPI for the backend
- PostgreSQL + pgvector for documents and embeddings
- n8n for booking notifications to the admin

The LLM provider can be swapped later (DeepSeek, Qwen, etc). For now
it runs in mock mode so I can test without a paid API.

## Status

- [x] sample workshop documents
- [x] basic FastAPI backend
- [x] document ingest and keyword search (`/documents`, `/search`).
  Embeddings and pgvector come later, search is keyword matching for now
- [x] chat endpoint (`POST /chat`), still mock mode: it quotes the
  best matching document section with its source, and hands off to
  the admin when nothing matches. Real LLM comes later
- [ ] booking and admin dashboard
- [ ] evaluation with the test questions in `data/evaluasi/`

How to run the backend is in `backend/README.md`.

## Notes

- Prices, opening hours, and warranty info have to come from the
  documents. The bot should never invent numbers.
- Customer data does not go in this repo.
- WhatsApp will use the official API, not an unofficial bot.
