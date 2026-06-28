# Real-Time Voice AI Phone Agent

This repository contains a production-ready microservice for a Real-Time Voice AI Agent. 
It connects via WebSockets to Twilio Media Streams, processes incoming audio using AI, queries local databases in real-time, and responds with synthetic voice.

## Architecture

* **FastAPI:** Handles HTTP webhooks and high-throughput WebSockets.
* **Twilio:** Ingests phone calls and streams raw G.711 audio.
* **LLM Engine:** Manages conversational state and function calling.
* **SQLite:** Local database for real-time inventory checks.

## Quickstart

1. Run `docker-compose up --build`.
2. Expose port 8000 using ngrok.
3. Point your Twilio Webhook to `wss://<your-ngrok-url>/stream`.
