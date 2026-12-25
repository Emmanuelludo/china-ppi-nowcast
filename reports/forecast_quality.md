# Forecast sense check

Latest saved target: **2026-12**. Checked: 2026-12-25.

Checks use frozen inputs and model artifacts. No forecasts or fitted models are changed. Current-month forecasts remain pending until their required price windows are available.

## Comparable forecasts

| Model | Timing | Panel | PPI MoM | Used product features | Outside training range | Features with <12 training months | Historical MAE | Recent MAE (N) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| CatBoost | Early month | All historical products | -0.369% | 50 | 2 | 8 | 0.329 | 0.494 (10) |
| HistGradientBoosting | Early month | All historical products | -0.318% | 50 | 2 | 8 | 0.341 | 0.409 (10) |
| LightGBM | Early month | All historical products | -0.345% | 50 | 2 | 8 | 0.327 | 0.410 (10) |
| Product ridge | Early month | All historical products | -0.650% | 42 | 0 | 0 | 0.253 | 0.301 (10) |
| XGBoost | Early month | All historical products | -0.349% | 50 | 2 | 8 | 0.332 | 0.442 (10) |
| CatBoost | Early + carry-in | All historical products | -0.334% | 100 | 5 | 16 | 0.340 | 0.457 (10) |
| HistGradientBoosting | Early + carry-in | All historical products | -0.192% | 100 | 5 | 16 | 0.348 | 0.410 (10) |
| LightGBM | Early + carry-in | All historical products | -0.253% | 100 | 5 | 16 | 0.334 | 0.390 (10) |
| Product ridge | Early + carry-in | All historical products | -0.349% | 82 | 0 | 0 | 0.280 | 0.361 (10) |
| XGBoost | Early + carry-in | All historical products | -0.325% | 100 | 5 | 16 | 0.340 | 0.439 (10) |
| CatBoost | Two-survey period | All historical products | -0.464% | 50 | 2 | 8 | 0.326 | 0.485 (8) |
| HistGradientBoosting | Two-survey period | All historical products | -0.368% | 50 | 2 | 8 | 0.328 | 0.498 (8) |
| LightGBM | Two-survey period | All historical products | -0.388% | 50 | 2 | 8 | 0.329 | 0.482 (8) |
| Product ridge | Two-survey period | All historical products | -0.795% | 40 | 0 | 0 | 0.246 | 0.337 (8) |
| XGBoost | Two-survey period | All historical products | -0.359% | 50 | 2 | 8 | 0.329 | 0.469 (8) |
| CatBoost | 20th-to-20th | Stable products | -0.291% | 25 | 0 | 0 | 0.333 | 0.404 (10) |
| HistGradientBoosting | 20th-to-20th | Stable products | -0.224% | 25 | 0 | 0 | 0.335 | 0.405 (10) |
| LightGBM | 20th-to-20th | Stable products | -0.258% | 25 | 0 | 0 | 0.328 | 0.399 (10) |
| Product ridge | 20th-to-20th | Stable products | -0.541% | 25 | 0 | 0 | 0.282 | 0.317 (10) |
| XGBoost | 20th-to-20th | Stable products | -0.289% | 25 | 0 | 0 | 0.333 | 0.422 (10) |
| CatBoost | 20th-to-20th | All historical products | -0.341% | 50 | 3 | 8 | 0.343 | 0.496 (10) |
| Economic / ML hybrid (NBS prices) | 20th-to-20th | All historical products | -0.485% | 50 | 3 | 8 | 0.268 | 0.364 (10) |
| HistGradientBoosting | 20th-to-20th | All historical products | -0.078% | 50 | 3 | 8 | 0.349 | 0.456 (10) |
| LightGBM | 20th-to-20th | All historical products | -0.180% | 50 | 3 | 8 | 0.339 | 0.436 (10) |
| Random forest | 20th-to-20th | All historical products | -0.151% | 50 | 3 | 8 | 0.357 | 0.469 (10) |
| Product ridge | 20th-to-20th | All historical products | -0.675% | 42 | 1 | 0 | 0.276 | 0.334 (10) |
| Sector-first regression | 20th-to-20th | All historical products | -0.481% | 50 | 3 | 8 | 0.255 | 0.379 (10) |
| XGBoost | 20th-to-20th | All historical products | -0.185% | 50 | 3 | 8 | 0.348 | 0.449 (10) |

MAE is in percentage points. Recent means the last 12 calendar months in the stored rolling validation; missing-window months are excluded, so N can be less than 12. All accuracy statistics are pseudo-real-time, not prospective evidence.

## Interpretation

- 20th-to-20th: 4 product boosters span **-0.341% to -0.078%**; median **-0.183%**. This is descriptive agreement, not an ensemble or confidence interval.
- Two-survey period: 4 product boosters span **-0.464% to -0.359%**; median **-0.378%**. This is descriptive agreement, not an ensemble or confidence interval.
- Early month: 4 product boosters span **-0.369% to -0.318%**; median **-0.347%**. This is descriptive agreement, not an ensemble or confidence interval.
- Early + carry-in: 4 product boosters span **-0.334% to -0.192%**; median **-0.289%**. This is descriptive agreement, not an ensemble or confidence interval.
- Ridge 20th-to-20th panel sensitivity: **0.134 pp** between all-product and stable-product versions. Compare both panels alongside their rolling errors; a sign reversal warrants investigation.
- Several product changes can lie outside the fitted training range. Linear models extrapolate; trees often saturate. Both require monitoring.
- Short-history product series and missingness indicators can encode basket/regime changes. Tight agreement among correlated boosters does not establish independent confirmation.
- Sector-first and hybrid models remain useful comparisons: judge their full and recent validation alongside the pure product models.
- The direct circulation-price index has no PPI weights or calibration and is excluded from all PPI summaries.
- Do not combine early forecasts with later forecasts into one mean. They represent different information sets.
- At least six prospective outcomes are still required before strong model-ranking claims.

## Sparse series and extrapolation

- Japonica rice (japonica): live change outside this feature’s fitted historical range.
