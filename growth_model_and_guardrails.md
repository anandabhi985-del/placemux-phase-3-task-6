# Growth Model & Guardrail Metrics Architecture

## 1. North-Star Metric Definition
* **North-Star Metric:** **Weekly Active Converting Users (WACU)**
* **Definition:** Unique active users who successfully complete at least one paid transaction within a 7-day rolling window.
* **Why it matters:** Captures real product value delivery rather than vanity metrics (like raw page visits).

---

## 2. Mathematical Growth Model & Input Levers
The North-Star Metric is mathematically modeled across four upstream input levers[cite: 5]:

$$\text{WACU} = \text{Total Sessions} \times \text{Search Rate} \times \text{Search-to-Checkout Rate} \times \text{Checkout Conversion Rate}$$

### Input Drivers Breakdown
1. **Top-of-Funnel Traffic ($\text{Total Sessions}$):** Overall volume of user sessions entering the application.
2. **Search Engagement Rate ($\text{Search Rate}$):** $\%$ of sessions that execute a placement/item search.
3. **Intent Rate ($\text{Search-to-Checkout}$):** $\%$ of searching users who initiate a checkout flow.
4. **Fulfillment Efficiency ($\text{Checkout Conversion}$):** $\%$ of checkouts that successfully execute payment.

---

## 3. Guardrail Metrics (Must Never Degrade)
To ensure growth isn't gamed at the expense of system health or user trust, the following guardrails are enforced:

| Guardrail Metric | Maximum Allowed Threshold | Action Triggered on Breach |
| :--- | :--- | :--- |
| **HTTP 500 Error Rate** | $< 1.0\%$ of total requests | Freeze growth deployments & trigger incident response |
| **P95 Checkout Latency** | $< 1000\text{ms}$ | Prioritize backend performance tuning in Sprint backlog |
| **Cart Abandonment Rate** | $< 35.0\%$ | Trigger automated payment gateway diagnostic check |