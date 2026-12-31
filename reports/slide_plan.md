# InsightBridge slide plan

**Author:** Ray | **Reference:** SalesCast, Workora Task 04 | **Audience:** retail operations manager

**Business question:** Should the business use daily sales forecasts instead of a simple historical baseline to support short-term inventory and sales planning?

| Slide and purpose | Finding-based headline | Evidence and visual | Plain language and intended takeaway | Exclude |
|---|---|---|---|---|
| 1. Question and decision | Daily sales forecasts could support better short-term planning | Question, planning context, decision owner. No chart. | Compare a daily forecast with the existing simple rule before adopting it. | Generic data science background |
| 2. Data and scope | 731 days of sales data allow an eight-week forecasting test | Timeline: 675 days from Jan 2024 to Nov 5, 2025; 56 days Nov 6–Dec 31, 2025. Synthetic sales. | Historical days build forecasts; unseen days measure misses. | Preprocessing code, dataset screenshot |
| 3. Main finding | The best tested forecast reduced average error by 15.1% | One horizontal bar chart: Holt-Winters ₹6,129; seasonal naive ₹7,216; 28-day moving average ₹14,054. | Average daily absolute miss is about ₹6,129; 15.1% lower than the weekly baseline. | Formulas, optimization parameters, other charts |
| 4. Recommendation | A controlled pilot is the next step before wider adoption | Four-week proposed pilot, owner, daily use, weekly comparison and review. No chart. | Pilot on real data alongside current planning inputs and expand only after validation. | SKU quantity decisions inferred from aggregate sales |
| 5. Limits | The forecast is promising, but real-business validation is still needed | Synthetic data, 56-day test, average 10.78% absolute percentage difference, uncertain future. No chart. | Real-world monitoring and product-level inputs are needed. | Claims of commercial savings, guaranteed accuracy |

## Words to change

- MAE → average daily absolute forecast miss.
- MAPE → average absolute percentage difference from actual sales.
- Held-out set → unseen evaluation days.
- Seasonal naive → repeat last week's sales for each weekday.
- Fixed origin → prediction made from one historical cutoff.

## Manual presentation checks

Five slides, finding-led headlines, zero or one chart per slide, rounded numbers with rupee or percentage units, actionable recommendation and honest limits.
