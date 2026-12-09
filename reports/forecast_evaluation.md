# Forecast archive evaluation

Forecast rows are joined to official results without altering the frozen registry.
With fewer than six prospective target months, individual errors should be read directly
and aggregate ranking should not be treated as decisive.

| Model | Vintage | n | MAE | RMSE | Bias | Direction |
|---|---|---:|---:|---:|---:|---:|
| Category-factor regression | early | 4 | 0.923 | 1.010 | -0.923 | 1.000 |
| Category-factor regression | final | 2 | 0.364 | 0.437 | -0.364 | 1.000 |
| Economic / ML hybrid (NBS prices) | early | 5 | 0.662 | 0.741 | -0.305 | 0.800 |
| Economic / ML hybrid (NBS prices) | final | 5 | 0.384 | 0.507 | 0.007 | 0.800 |
| HistGradientBoosting | early | 5 | 0.518 | 0.589 | -0.224 | 0.800 |
| HistGradientBoosting | final | 5 | 0.300 | 0.398 | 0.033 | 0.800 |
| Product ridge | early | 5 | 0.459 | 0.592 | 0.006 | 0.800 |
| Product ridge | final | 5 | 0.313 | 0.558 | 0.313 | 0.800 |
| Random forest | early | 5 | 0.534 | 0.590 | -0.249 | 0.800 |
| Random forest | final | 5 | 0.347 | 0.410 | -0.005 | 0.800 |
| Sector-first regression | early | 5 | 0.868 | 0.953 | -0.450 | 0.400 |
| Sector-first regression | final | 5 | 0.462 | 0.604 | -0.005 | 0.800 |
| Direct trimmed price tracker | final | 4 | 2.250 | 2.531 | -0.327 | 1.000 |
| 20th-to-20th ridge | final | 4 | 0.256 | 0.318 | -0.188 | 1.000 |
