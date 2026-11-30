# China PPI dashboard

**[Open the live PPI dashboard](https://china-ppi-nowcast-live.clumsy-cyclic-aqua.chatgpt.site)** — model forecasts, accuracy and source dates.

[Project home](../README.md) · [Model details](../docs/METHODOLOGY.md) · [English product glossary](../docs/PRODUCTS.md)

## Current update: November 2026

Current-month forecasts are available below.

Report refreshed: 2026-12-01. Saved forecast timestamps are preserved.

**Holiday adjustment for 2026-10:1-10.** Affected timings use the per-product midpoint of 2026-09:21-end and 2026-10:11-20. The 20th-to-20th estimates use observed prices.

## Latest available forecasts: November 2026

**20th-to-20th · 5 product-price estimators · Median -0.233% MoM**

0 of 5 displayed models project an increase; 5 project a decline. The estimates span **-0.396% to -0.155%**. The median describes this model group; it is not a selected ensemble or a confidence interval.

![Forecast comparison](forecast_comparison.svg)

**How to read this:** +0.7% means prices are projected to be 0.7% higher than the previous month. These forecasts concern headline PPI month-on-month change, not year-on-year inflation.

**Price dates:** Current month 11–20 average prices compared with the previous month’s 11–20 averages. These are period averages, not point prices observed exactly on the 20th.

## Robustness check

Ridge changes by **0.131 percentage points** between the all-product and stable-product 20th-to-20th panels. This measures sensitivity to product coverage; read it alongside rolling forecast errors. Several live product changes exceed their fitted historical ranges.

[Read the forecast sense check, recent errors and all retained model estimates](forecast_quality.md)

Booster agreement is narrower than historical forecast errors; it is not a prediction interval. Sector-first and hybrid comparisons remain visible in the quality report.

## Adaptive monitoring

**28 model specifications monitored · 0 active challenger trials · 0 queued refits.** Four released outcomes trigger monitoring; six future matched outcomes determine a provisional promotion.

[Open monitoring, diagnostics and champion–challenger decisions](adaptive.md)

## What each model does

| Active product model | Mechanism |
|---|---|
| XGBoost | Shallow boosted trees learn nonlinear relationships between individual product-price changes and headline PPI. |
| CatBoost | Regularized boosted trees provide an independent nonlinear estimate and handle structural missing prices. |
| LightGBM | A strongly constrained tree booster tests an alternative way of learning product-price interactions. |
| HistGradientBoosting | Histogram-based gradient boosting provides a simpler tree-booster benchmark with native missing-value handling. |
| Product ridge | Regularized linear regression uses observed-value scaling, fold-local product eligibility and chronological tuning. Sparse missing inputs map to the observed training mean. |

## Other retained comparisons

Random forest, sector-first regression and the economic / ML hybrid remain available in the detailed view. Stable-product panels test basket sensitivity. The direct market-price tracker is shown separately as an uncalibrated price index. Category-factor models are retired.

## Explore

- **[Live dashboard](https://china-ppi-nowcast-live.clumsy-cyclic-aqua.chatgpt.site)** — loads the latest frozen forecasts directly from this repository.
- [All current model estimates and release availability](product_latest.md)
- [Product and sector attributions in English](attributions.md)
- [Ridge revision: specifications, validation and August comparison](ridge_revision.md)
- [Historical accuracy](product_candidates.md) · [Prospective performance](product_performance.md)
- [Source and pipeline status](latest.md)
- [Frozen August forecast archive](august_2026_frozen.md)

Historical accuracy is pseudo-real-time. Keep accumulating prospective outcomes before ranking models. Product attributions explain the model output, not causal economic contributions.
