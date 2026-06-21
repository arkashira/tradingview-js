# STORIES.md

## Epic 1 – Core API Functionality  
**Goal:** Provide a solid foundation for fetching historical and current market data.

| # | User Story | Acceptance Criteria |
|---|------------|---------------------|
| 1 | **As a JavaScript developer, I want to fetch historical OHLCV data for a symbol, so that I can perform back‑testing.** | • `getHistorical(symbol, timeframe, start, end)` returns an array of objects `{timestamp, open, high, low, close, volume}`.<br>• Supports at least 1m, 5m, 15m, 1h, 1d timeframes.<br>• Handles pagination automatically and returns all requested data.<br>• Throws a descriptive error if the symbol or timeframe is invalid. |
| 2 | **As a developer, I want to retrieve the current quote for a symbol, so that I can display live price.** | • `getQuote(symbol)` returns `{bid, ask, last, timestamp}`.<br>• Response time < 200 ms under normal load.<br>• Caches the result for 5 s to reduce API calls. |
| 3 | **As a developer, I want to list all available symbols, so that I can populate dropdowns.** | • `listSymbols()` returns an array of `{symbol, name, exchange}`.<br>• Supports optional filtering by exchange or keyword.<br>• Response time < 500 ms. |

---

## Epic 2 – Authentication & Security  
**Goal:** Securely manage API keys and user sessions.

| # | User Story | Acceptance Criteria |
|---|------------|---------------------|
| 4 | **As a developer, I want to provide my API key and secret to the wrapper, so that it can authenticate requests.** | • Wrapper accepts `{ apiKey, apiSecret }` via constructor or environment variables.<br>• Keys are stored in memory only; never logged or persisted.<br>• Throws an error if keys are missing or malformed. |
| 5 | **As a developer, I want the wrapper to automatically refresh expired tokens, so that my application stays online.** | • Detects 401/403 responses and triggers token refresh.<br>• Retries the original request after refresh.<br>• Logs a warning if refresh fails after 3 attempts. |
| 6 | **As a security engineer, I want to enforce rate‑limit compliance, so that the wrapper does not exceed TradingView limits.** | • Implements a configurable request queue with a default limit of 60 req/min.<br>• Exposes `setRateLimit(limit)` to adjust.<br>• Throws `RateLimitExceededError` when the limit is breached. |

---

## Epic 3 – Real‑Time Data Streaming  
**Goal:** Enable live market data feeds for charting and bots.

| # | User Story | Acceptance Criteria |
|---|------------|---------------------|
| 7 | **As a trader, I want to subscribe to real‑time tick updates for a symbol, so that I can react instantly.** | • `subscribe(symbol, callback)` registers a callback receiving `{timestamp, price, volume}`.<br>• Unsubscribing via `unsubscribe(symbol)` stops updates.<br>• Guarantees at least 95 % of ticks are delivered within 100 ms. |
| 8 | **As a developer, I want to receive aggregated candle updates, so that I can update charts.** | • `subscribeCandle(symbol, timeframe, callback)` emits `{timestamp, open, high, low, close, volume}` when a candle closes.<br>• Supports all timeframes used in Epic 1. |
| 9 | **As a developer, I want to handle connection drop‑outs gracefully, so that the stream recovers automatically.** | • Auto‑reconnects with exponential back‑off up to 5 attempts.<br>• Emits `on('reconnect', attempt)` events.<br>• Maintains subscription state after reconnection. |

---

## Epic 4 – Order Management (Optional for MVP, but included for completeness)  
**Goal:** Allow placing, canceling, and querying orders.

| # | User Story | Acceptance Criteria |
|---|------------|---------------------|
|10 | **As a bot developer, I want to place a market order, so that I can execute trades automatically.** | • `placeOrder({symbol, side, quantity, type:'market'})` returns `{orderId, status, filledQuantity, avgPrice}`.<br>• Validates inputs and returns descriptive errors. |
|11 | **As a developer, I want to cancel an existing order, so that I can manage risk.** | • `cancelOrder(orderId)` returns `{orderId, status}`.<br>• Handles non‑existent order IDs gracefully. |
|12 | **As a developer, I want to fetch my open orders, so that I can monitor positions.** | • `listOpenOrders(symbol?)` returns an array of orders with `{orderId, symbol,
