# China PPI nowcast

**Target: 2026-12 · Headline PPI month-on-month change**

Report refreshed: 2026-12-25T17:26:23.332378+08:00. Forecast timestamps remain fixed when inputs are unchanged.

Current-month price windows incorporated: **1-10, 11-20**.

[Model explanations](../docs/METHODOLOGY.md) · [English product glossary](../docs/PRODUCTS.md) · [Attributions](attributions.md) · [Performance](product_candidates.md)

## Product-price models

All values are predicted official PPI MoM percentages. A dash means that model/timing combination has no saved output.

| Model | 20th-to-20th | Two-survey period | Early month | Early + carry-in |
|---|---:|---:|---:|---:|
| XGBoost | -0.185% | -0.359% | -0.349% | -0.325% |
| CatBoost | -0.341% | -0.464% | -0.369% | -0.334% |
| LightGBM | -0.180% | -0.388% | -0.345% | -0.253% |
| HistGradientBoosting | -0.078% | -0.368% | -0.318% | -0.192% |
| Product ridge | -0.675% | -0.795% | -0.650% | -0.349% |
| Random forest | -0.151% | — | — | — |
| Sector-first regression | -0.481% | — | — | — |
| Economic / ML hybrid (NBS prices) | -0.485% | — | — | — |

## Stable-product sensitivity

These models use only series with complete coverage in their training sample.

| Model | 20th-to-20th | Two-survey period | Early month | Early + carry-in |
|---|---:|---:|---:|---:|
| XGBoost | -0.289% | — | — | — |
| CatBoost | -0.291% | — | — | — |
| LightGBM | -0.258% | — | — | — |
| HistGradientBoosting | -0.224% | — | — | — |
| Product ridge | -0.541% | — | — | — |

## Direct market-price tracker

This is an uncalibrated circulation-market price index, **not an official PPI forecast**. It is excluded from forecast summaries.

- 20th-to-20th: **-3.096%**.

## How to read the timings

- **20th-to-20th:** current versus previous month’s 11–20 period prices.
- **Two-survey period:** average of 1–10 and 11–20 prices versus the same previous-month periods.
- **Early month:** current versus previous 1–10 prices.
- **Early + carry-in:** early-month features plus the change from the previous 21–end period.

Active models are retained for comparison. Category-factor models are retired; historical records remain archived. No permanent winner or weighted ensemble has been selected.

Training-source coverage: 2014-01-01 to 2026-09-10. This is the fitted model's training snapshot, not the latest live-data cutoff.

## Source releases used

| Price window | Publication time | Official source |
|---|---|---|
| 2026-11 / 1-10 | 2026-11-14 01:30:00+00:00 | [NBS release](https://www.stats.gov.cn/sj/zxfb/202611/t20261113_1965820.html) |
| 2026-11 / 11-20 | 2026-11-24 01:30:00+00:00 | [NBS release](https://www.stats.gov.cn/sj/zxfb/202611/t20261123_1965935.html) |
| 2026-11 / 21-end | 2026-12-04 01:30:00+00:00 | [NBS release](https://www.stats.gov.cn/sj/zxfb/202612/t20261203_1966001.html) |
| 2026-12 / 1-10 | 2026-12-14 01:30:00+00:00 | [NBS release](https://www.stats.gov.cn/sj/zxfb/202612/t20261214_1966062.html) |
| 2026-12 / 11-20 | 2026-12-24 01:30:00+00:00 | [NBS release](https://www.stats.gov.cn/sj/zxfb/202612/t20261223_1966146.html) |

## Forecast archive

[Immutable forecasts and input rows](../data/product/vintages/) · [Saved model objects](../models/)
