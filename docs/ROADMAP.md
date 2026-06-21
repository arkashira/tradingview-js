# ROADMAP.md – tradingview-js

> **Project**: tradingview-js  
> **Owner**: Axentx Product Team  
> **Repo**: `arkashira/tradingview-js`  
> **Goal**: Deliver a production‑grade JavaScript wrapper for the TradingView API that empowers developers to build trading bots, financial dashboards, and data‑visualisation tools with minimal friction.

---

## 1. Vision & Success Criteria

| Success Metric | Target |
|----------------|--------|
| **MVP Release** | 3 months from start |
| **User Adoption** | ≥ 200 active GitHub stars / 50 npm downloads per week |
| **Revenue Validation** | 5 paying customers (enterprise SaaS) within 6 months |
| **Performance** | 95 % of API calls < 200 ms latency |
| **Documentation** | 100 % coverage of public API surface |
| **Community** | ≥ 10 open‑source contributors by Q3 |

---

## 2. MVP Milestone – “Launch Ready” (Must‑Have)

| Feature | Description | MVP‑Critical? |
|---------|-------------|---------------|
| **Authentication Layer** | OAuth2 / API key support, token refresh, secure storage | ✅ |
| **Market Data API** | Real‑time ticker, historical candles, order book snapshots | ✅ |
| **WebSocket Integration** | Live updates for trades, quotes, and market depth | ✅ |
| **Basic Charting SDK** | Minimal chart component (candlestick + OHLC) | ✅ |
| **Order Execution** | Place, cancel, and query orders (market, limit, stop) | ✅ |
| **Error Handling & Retries** | Structured error objects, exponential back‑off | ✅ |
| **TypeScript Definitions** | Full type coverage for all public APIs | ✅ |
| **CLI Tool** | Quick‑start generator for a demo bot | ❌ (nice‑to‑have) |
| **Unit & Integration Tests** | ≥ 80 % coverage, CI on GitHub Actions | ✅ |
| **Documentation** | README, API reference, example usage | ✅ |
| **License & Governance** | MIT license, contribution guidelines | ✅ |

> **MVP‑Critical** items are marked ✅. All others are optional but recommended for a polished launch.

---

## 3. Version 1 (v1) – “Feature‑Rich Core”

| Theme | Deliverables | Notes |
|-------|--------------|-------|
| **Advanced Charting** | • Custom indicator support (SMA, EMA, RSI, MACD) <br>• Overlay & sub‑chart creation <br>• Export to PNG/CSV | Leverage existing charting libs (e.g., Lightweight‑Charts) |
| **Back‑Testing Engine** | • Historical data replay <br>• Strategy API (onTick, onBar) <br>• Performance metrics (Sharpe, drawdown) | Use in‑memory data store; optional persistence |
| **Portfolio Management** | • Multi‑symbol positions <br>• Risk‑management helpers (stop‑loss, take‑profit) | Expose simple API for portfolio state |
| **Plugin Architecture** | • Hook system for custom data sources <br>• Marketplace for community plugins | Future‑proof for AI‑powered extensions |
| **CLI & Boilerplate** | • Project scaffolder <br>• Docker‑based dev environment | Accelerate onboarding |
| **Testing & CI Enhancements** | • End‑to‑end tests with mocked TradingView API <br>• Performance benchmarks | Ensure regression safety |
| **Documentation & Tutorials** | • Step‑by‑step guides (bot, dashboard, indicator) | Increase developer adoption |

> **Timeline**: 6 months after MVP (Month 4‑9)

---

## 4. Version 2 (v2) – “Enterprise & AI‑First”

| Theme | Deliverables | Notes |
|-------|--------------|-------|
| **AI‑Driven Insights** | • Sentiment analysis from news feeds <br>• Predictive models (ARIMA, LSTM) <br>• Auto‑generated trading signals | Integrate with Axentx AI‑workforce pipeline |
| **Cross‑Platform Support** | • Native mobile SDK (React Native) <br>• Electron wrapper for desktop apps | Expand developer audience |
| **Performance Optimisation** | • Connection pooling <br>• Batch API calls <br>• Caching layer (Redis) | Target sub‑100 ms latency |
| **Compliance & Security** | • GDPR‑ready data handling <br>• Audit logs <br>• Role‑based access control | For regulated markets |
| **Marketplace & Ecosystem** | • Plugin store <br>• API key marketplace <br>• Community voting | Encourage third‑party innovation |
| **Enterprise SaaS Layer** |
