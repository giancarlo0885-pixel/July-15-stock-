# GARIBALDI MARKET ORACLE™

A 24/7 paper-trading and market-intelligence platform built around a collaborative Oracle Council of specialist workers.

## Included
- Streamlit dashboard
- PostgreSQL with SQLite fallback
- Continuous stock and crypto paper-trading workers
- Specialist departments for markets, macro, technology, energy, metals, agriculture, transport, healthcare, real estate, consumer, crypto, news, sentiment, risk, opportunity, learning, and devil's advocate
- Chief Oracle collective decision engine
- High-conviction scoring and trade filtering
- Portfolio, positions, trades, signals, worker heartbeat, and learning tables
- Risk controls, stop-losses, take-profits, exposure limits, cooldowns, and emergency pause
- Yahoo Finance market data with graceful fallback
- News hooks for NewsAPI and Finnhub
- Beginner-friendly explanations and Mission Control
- $200 default paper-trading balance

## Railway services
Web: `streamlit run app.py --server.address 0.0.0.0 --server.port $PORT`
Stock worker: `python stock_worker.py`
Crypto worker: `python crypto_worker.py`
Intelligence worker: `python intelligence_worker.py`

Use the same DATABASE_URL for every service. This release is paper trading only and does not guarantee profits.
