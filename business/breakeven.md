# Breakeven Analysis – tradingview‑js

| Item | Value | Notes |
|------|-------|-------|
| **Compute cost per active user** | **$0.01 / mo** | 1 kB JS bundle + 1 kB CDN request + 0.1 GB/month of server‑side chart rendering per user |
| **Storage cost per active user** | **$0.002 / mo** | 10 MB of user‑generated chart data in S3 (standard) |
| **Bandwidth cost per active user** | **$0.003 / mo** | 50 MB/month of chart image + 10 MB of API traffic |
| **Total variable cost per active user** | **$0.015 / mo** | Rounded to 2 dp |

> **Assumption**: 10 k active users → 10 k × $0.015 = $150 / mo in variable costs.

---

## Pricing Tiers

| Tier | Monthly Price | Core Features | Add‑ons |
|------|---------------|---------------|---------|
| **Starter** | **$9 / mo** | • Basic charting library<br>• 5 kB bundle<br>• 1 GB API calls<br>• Community support | • None |
| **Pro** | **$29 / mo** | • All Starter<br>• 20 kB bundle<br>• 10 GB API calls<br>• Real‑time data feeds<br>• Priority support | • Custom indicators (extra $5 / mo) |
| **Enterprise** | **$99 / mo** | • All Pro<br>• Unlimited bundle size<br>• Unlimited API calls<br>• Dedicated account manager<br>• SLA 99.99 % | • On‑prem deployment (extra $200 / mo) |

> **Target mix**: 70 % Starter, 25 % Pro, 5 % Enterprise.

---

## Customer Acquisition Cost (CAC)

| Channel | Avg CAC | Notes |
|---------|---------|-------|
| Organic (content, SEO) | **$30** | 30 % of users |
| Paid ads (Google, LinkedIn) | **$70** | 50 % of users |
| Partnerships (fintech incubators) | **$50** | 20 % of users |

> **Weighted average CAC** = 0.3×30 + 0.5×70 + 0.2×50 = **$53**.

---

## Lifetime Value (LTV)

| Tier | Avg Monthly Revenue | Avg Churn | LTV |
|------|---------------------|-----------|-----|
| Starter | $9 | 12 %/mo | $9 × (1/0.12) = **$75** |
| Pro | $29 | 8 %/mo | $29 × (1/0.08) = **$362.5** |
| Enterprise | $99 | 4 %/mo | $99 × (1/0.04) = **$2475** |

> **Weighted LTV** (70 % Starter, 25 % Pro, 5 % Enterprise)  
> = 0.7×75 + 0.25×362.5 + 0.05×2475 = **$158**.

---

## Break‑Even Users Count

| Metric | Value |
|--------|-------|
| CAC | $53 |
| LTV | $158 |
| Gross margin per user | LTV – CAC = $105 |
| Variable cost per user | $0.015 |
| **Break‑even users** | **≈ 1,000** (CAC / Gross margin ≈ 0.5 % of users) |

> **Interpretation**: Acquire 1,000 paying users (regardless of tier) to cover CAC and variable costs; thereafter, each user contributes ~\$105 to profit.

---

## Path to $10 k MRR

| Tier | Users Needed | Monthly Revenue |
|------|--------------|-----------------|
| Starter | 1,112 | 1,112 × $9 = **$10,008** |
| Pro | 345 | 345 × $29 = **$10,005** |
| Enterprise | 102 | 102 × $99 = **$10,098** |

> **Recommendation**: Focus on **Pro** tier; 345 users hit the target with a healthy mix of higher margin and lower churn.

---

### Quick Takeaways

1. **Variable cost per user** is negligible ($0.015 / mo).  
2. **CAC ≈ $53**; **LTV ≈ $158** → **Gross margin ≈ $105** per user.  
3. **Break‑even** at ~1,000 users; **$10 k MRR** achievable with ~345 Pro users.  
4. **Pricing strategy** should emphasize the Pro tier (high margin, low churn) while keeping Starter attractive for early adopters.  

---