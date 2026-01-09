# Mini Trading Backend

## Overview
This project is a simplified stock trading backend built using FastAPI.
It provides REST APIs for instruments, order placement, trades, and portfolio tracking.

---

## Setup and Run Instructions
1. Install Python 3.11+
2. Create virtual environment:
   python -m venv venv
3. Activate venv:
   venv\Scripts\activate
4. Install dependencies:
   pip install -r requirements.txt
5. Run server:
   uvicorn app.main:app --reload

Swagger UI:
http://127.0.0.1:8000/docs

---

## API Details

### GET /api/v1/instruments
Returns the list of tradable instruments.

### POST /api/v1/orders
Places BUY or SELL orders.
Supports MARKET and LIMIT orders.

### GET /api/v1/orders/{orderId}
Fetches order status.

### GET /api/v1/trades
Returns executed trades.

### GET /api/v1/portfolio
Returns portfolio holdings.

---

## Assumptions
- Single user system
- No authentication implemented
- In-memory data storage
- Market orders execute immediately
- Limit orders are not matched

---

## Sample API Usage

### Get Instruments
```bash
curl -X GET http://127.0.0.1:8000/api/v1/instruments
