# China PPI nowcast

**Target: 2026-11 · Headline PPI month-on-month change**

Report refreshed: 2026-12-01T02:53:19.012030+08:00. Forecast timestamps remain fixed when inputs are unchanged.

Current-month price windows incorporated: **1-10, 11-20**.

[Model explanations](../docs/METHODOLOGY.md) · [English product glossary](../docs/PRODUCTS.md) · [Attributions](attributions.md) · [Performance](product_candidates.md)

## Product-price models

All values are predicted official PPI MoM percentages. A dash means that model/timing combination has no saved output.

**Holiday adjustment for 2026-10:1-10.** Each matched product uses the midpoint of its observed 2026-09:21-end and 2026-10:11-20 prices. The adjustment applies to the comparison month.

| Model | 20th-to-20th | Two-survey period | Early month | Early + carry-in |
|---|---:|---:|---:|---:|
| XGBoost | -0.260% | -0.166% | +0.106% | +0.029% |
| CatBoost | -0.396% | -0.372% | -0.152% | -0.218% |
| LightGBM | -0.191% | -0.211% | +0.132% | -0.007% |
| HistGradientBoosting | -0.155% | -0.231% | +0.113% | -0.006% |
| Product ridge | -0.233% | -0.180% | -0.065% | -0.072% |
| Random forest | -0.227% | — | — | — |
| Sector-first regression | -0.162% | — | — | — |
| Economic / ML hybrid (NBS prices) | -0.333% | — | — | — |

## Stable-product sensitivity

These models use only series with complete coverage in their training sample.

| Model | 20th-to-20th | Two-survey period | Early month | Early + carry-in |
|---|---:|---:|---:|---:|
| XGBoost | -0.416% | — | — | — |
| CatBoost | -0.337% | — | — | — |
| LightGBM | -0.371% | — | — | — |
| HistGradientBoosting | -0.344% | — | — | — |
| Product ridge | -0.364% | — | — | — |

## Direct market-price tracker

This is an uncalibrated circulation-market price index, **not an official PPI forecast**. It is excluded from forecast summaries.

- 20th-to-20th: **-3.458%**.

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
| 2026-09 / 21-end | 2026-10-09 01:30:00+00:00 | [NBS release](https://www.stats.gov.cn/sj/zxfb/202610/t20261008_1965465.html) |
| 2026-10 / 11-20 | 2026-10-24 01:30:00+00:00 | [NBS release](https://www.stats.gov.cn/zwfwck/sjfb/202610/t20261023_1965679.html) |
| 2026-10 / 21-end | 2026-11-04 01:30:00+00:00 | [NBS release](https://www.stats.gov.cn/sj/zxfb/202611/t20261103_1965738.html) |
| 2026-11 / 1-10 | 2026-11-14 01:30:00+00:00 | [NBS release](https://www.stats.gov.cn/sj/zxfb/202611/t20261113_1965820.html) |
| 2026-11 / 11-20 | 2026-11-24 01:30:00+00:00 | [NBS release](https://www.stats.gov.cn/sj/zxfb/202611/t20261123_1965935.html) |

## Forecast archive

[Immutable forecasts and input rows](../data/product/vintages/) · [Saved model objects](../models/)
