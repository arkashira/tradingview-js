# TECH_SPEC.md

---

## 1. Overview

**tradingview-js** is a TypeScript‑first JavaScript wrapper that exposes the full TradingView REST and WebSocket APIs in a developer‑friendly, strongly‑typed interface. It enables:

- **Financial analysis** – fetch symbol metadata, historical candles, and real‑time tick data.
- **Trading bots** – place, modify, and cancel orders via the TradingView brokerage integration.
- **Data visualization** – provide a ready‑to‑use data source for charting libraries (e.g., TradingView Charting Library, Highcharts, D3).

The library is designed for **Node.js** (v18+) and **browser** environments, with optional bundling for frontend use.

---

## 2. Architecture

```
┌───────────────────────┐
│  TradingView‑JS SDK    │
│  (npm package)         │
├───────────────────────┤
│  ┌─────────────────┐  │
│  │  API Client     │  │
│  │  (REST + WS)    │  │
│  └─────────────────┘  │
│  ┌─────────────────┐  │
│  │  Data Models    │  │
│  └─────────────────┘  │
│  ┌─────────────────┐  │
│  │  Event Bus      │  │
│  └─────────────────┘  │
│  ┌─────────────────┐  │
│  │  Caching Layer  │  │
│  └─────────────────┘  │
│  ┌─────────────────┐  │
│  │  Error Handler  │  │
│  └─────────────────┘  │
└───────────────────────┘
```

### 2.1 API Client

* **REST** – Axios‑based wrapper with automatic retries, rate‑limit handling, and exponential backoff.
* **WebSocket** – `ws` library with reconnection logic, heartbeat, and message queueing.

### 2.2 Data Models

All data is represented by TypeScript interfaces:

| Model | Description |
|-------|-------------|
| `SymbolInfo` | Metadata (name, exchange, type, price precision, etc.) |
| `Candle` | OHLCV + timestamp |
| `Order` | Order details (id, side, qty, price, status, timestamps) |
| `Trade` | Executed trade information |
| `ChartData` | Series of `Candle` objects for charting |

### 2.3 Event Bus

A lightweight `EventEmitter` that emits:

* `priceUpdate`
* `orderUpdate`
* `tradeExecuted`
* `error`

### 2.4 Caching Layer

In‑memory LRU cache (via `lru-cache`) for:

* Symbol metadata (TTL 24h)
* Historical bars (TTL 1h)
* Order status (TTL 30s)

### 2.5 Error Handler

Centralized error mapping to custom `TradingViewError` types with contextual information.

---

## 3. Components & Interfaces

| Component | Key Methods | Purpose |
|-----------|-------------|---------|
| **TradingViewClient** | `getSymbolInfo(symbol: string)`<br>`getHistorical(symbol: string, interval: string, from: number, to: number)`<br>`subscribe(symbol: string, interval: string)`<br>`unsubscribe(symbol: string)`<br>`placeOrder(order: OrderRequest)`<br>`cancelOrder(orderId: string)` | Core public API exposed to consumers. |
| **RestClient** | `request<T>(config: AxiosRequestConfig): Promise<T>` | Handles all REST calls. |
| **WebSocketClient** | `connect()`<br>`send(message: WSMessage)`<br>`on(event: string, handler: Function)` | Manages WS connection lifecycle. |
| **Cache** | `get<T>(key: string): T | undefined`<br>`set<T>(key: string, value: T, ttl?: number)` | Generic caching helper. |
| **EventBus** | `on(event: string, listener: Function)`<br>`emit(event: string, payload?: any)` | Publishes events to subscribers. |

---

## 4. Data Model (TypeScript)

```ts
export interface SymbolInfo {
  symbol: string;
  name: string;
  exchange: string;
  type: string;
  minPrice: number;
  maxPrice: number;
  pricePrecision: number;
  quantityPrecision: number;
  session: string;
  timezone: string;
}

export interface Candle {
  timestamp: number; // ms
  open: number;
  high: number;
  low: number;
  close: number;
  volume: number;
}

export interface OrderRequest {
  symbol: string;
  side: 'buy' | 'sell';
  quantity: number;
  type: 'market' | 'limit' | 'stop';
  price?: number;
  timeInForce?: 'GTC' | 'IOC' | 'FOK';
}

export interface Order {
  id: string;
  symbol: string;
  side: 'buy' | 'sell';
  quantity: number;
  price: number;
  status: 'pending' | 'filled' |
