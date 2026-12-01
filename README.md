# OrderPulse

A lightweight, event-driven webhook integration built with Python and FastAPI, simulating real-time order notifications between two independent applications.

*Part of [Workshop](https://github.com/kyraofx/workshop) — a collection of hands-on technical learning projects.*

**Category:** APIs & Integrations  
**Learning Focus:** Webhooks and event-driven architecture  
**Created:** November 2026  
**Status:** Completed  
**Availability:** Local Only

## Overview

OrderPulse simulates an e-commerce system where newly created orders automatically trigger webhook notifications. The receiving application validates incoming data, verifies authentication, prevents duplicate processing, and returns HTTP acknowledgments.

## Features

- Event-driven webhook notifications
- HTTP POST requests with JSON payloads
- Pydantic runtime data validation
- Shared-secret authentication through HTTP headers
- Environment variable management
- In-memory duplicate order detection
- HTTP response handling
- Server-side event logging

## Technologies

- Python
- FastAPI
- Pydantic
- Requests
- Uvicorn
- HTTP and JSON

## How It Works

1. The sender creates a simulated customer order.
2. An HTTP POST request sends the order and authentication header to the webhook endpoint.
3. Pydantic validates the incoming payload.
4. The receiver verifies the shared webhook secret.
5. The application checks whether the order has already been processed.
6. New orders are processed, while duplicate orders are skipped.
7. The receiver returns an HTTP response to the sender.

## Project Structure

- `receiver.py` — FastAPI webhook receiver
- `sender.py` — Order simulation and webhook sender
- `requirements.txt` — Project dependencies
- `.gitignore` — Excluded local and sensitive files
- `README.md` — Project documentation

## How to Run

Create and activate a virtual environment.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Terminal 1 — Receiver

```bash
export WEBHOOK_SECRET="orderpulse-test-secret"
uvicorn receiver:app --reload
```

### Terminal 2 — Sender

```bash
source .venv/bin/activate
export WEBHOOK_SECRET="orderpulse-test-secret"
python sender.py
```

### Local Endpoints

- Webhook: `POST http://localhost:8000/webhook/orders`
- Interactive API documentation: `http://localhost:8000/docs`

The secret shown above is for local demonstration only.

## Testing & Results

| Test Scenario | HTTP Status | Result |
|---|---|---|
| Valid order | 200 | Order received |
| Duplicate order | 200 | Duplicate processing skipped |
| Invalid payload | 422 | Validation failed |
| Invalid secret | 401 | Unauthorized request rejected |

All four scenarios were manually tested in a local development environment.

---

### About Workshop

Workshop is my personal collection of small technical projects created to explore technologies through hands-on learning and experimentation.

Projects are intentionally limited in scope. They may be deployed, run locally, remain experimental, or be unfinished. They are not intended for production use or active maintenance.
