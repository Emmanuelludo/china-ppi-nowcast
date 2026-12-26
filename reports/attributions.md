# What drives the forecasts?

Target month: **2026-12**.

[Back to latest forecasts](README.md) · [Product definitions](../docs/PRODUCTS.md)

SHAP values are model attributions in percentage points, not causal economic contributions. Baseline plus all product attributions equals the model forecast. Correlated products can share attribution differently across models.

## CatBoost — 20th-to-20th

Baseline: **+0.0253 pp** · Forecast: **-0.341% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Sulfuric acid (98%) | Monthly price change | -0.0832 |
| Liquefied petroleum gas (LPG) | Monthly price change | -0.0523 |
| Electrolytic copper (1#) | Monthly price change | -0.0361 |
| Methanol (premium grade) | Monthly price change | -0.0278 |
| Seamless steel pipe (219*6,20#) | Monthly price change | -0.0270 |
| Benzene (petroleum-derived,industrial grade) | Monthly price change | +0.0233 |
| Urea (small prills [source spelling]) | Monthly price change | -0.0225 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Monthly price change | -0.0206 |

| Sector | Attribution (pp) |
|---|---:|
| Chemicals | -0.1082 |
| Petroleum and natural gas | -0.0703 |
| Non-ferrous metals | -0.0567 |
| Ferrous metals | -0.0547 |
| Coal and coke | -0.0497 |
| Agricultural inputs | -0.0428 |
| Agricultural products | +0.0120 |
| Non-metallic mineral products | +0.0048 |
| Building materials | -0.0003 |
| Forest products | -0.0000 |

[Full attribution record](../data/product/vintages/2026-12/03d83526c60a1cb25fc9/shap.json)

## HistGradientBoosting — 20th-to-20th

Baseline: **+0.0301 pp** · Forecast: **-0.078% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Shanxi blended coal (5000 kcal/kg) | Monthly price change | +0.1081 |
| Sulfuric acid (98%) | Monthly price change | -0.0828 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | +0.0756 |
| Diesel (0#China VI) | Monthly price change | -0.0666 |
| Benzene (petroleum-derived,industrial grade) | Monthly price change | +0.0555 |
| Liquefied petroleum gas (LPG) | Monthly price change | -0.0492 |
| Methanol (premium grade) | Monthly price change | -0.0458 |
| Seamless steel pipe (219*6,20#) | Monthly price change | -0.0374 |

| Sector | Attribution (pp) |
|---|---:|
| Coal and coke | +0.1948 |
| Petroleum and natural gas | -0.1329 |
| Chemicals | -0.0627 |
| Agricultural inputs | -0.0558 |
| Ferrous metals | -0.0501 |
| Non-ferrous metals | -0.0232 |
| Non-metallic mineral products | +0.0147 |
| Agricultural products | +0.0085 |
| Forest products | -0.0024 |
| Building materials | +0.0005 |

[Full attribution record](../data/product/vintages/2026-12/0ea756e90c2323bbeddb/shap.json)

## LightGBM — 20th-to-20th

Baseline: **+0.0306 pp** · Forecast: **-0.180% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Sulfuric acid (98%) | Monthly price change | -0.0831 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | +0.0710 |
| Diesel (0#China VI) | Monthly price change | -0.0604 |
| Liquefied petroleum gas (LPG) | Monthly price change | -0.0567 |
| Standard blended coal (4500 kcal/kg) | Monthly price change | +0.0566 |
| Methanol (premium grade) | Monthly price change | -0.0409 |
| Benzene (petroleum-derived,industrial grade) | Monthly price change | +0.0404 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Monthly price change | -0.0355 |

| Sector | Attribution (pp) |
|---|---:|
| Coal and coke | +0.1633 |
| Petroleum and natural gas | -0.1449 |
| Agricultural inputs | -0.0743 |
| Ferrous metals | -0.0590 |
| Chemicals | -0.0582 |
| Non-ferrous metals | -0.0383 |
| Non-metallic mineral products | +0.0113 |
| Agricultural products | -0.0113 |
| Building materials | +0.0021 |
| Forest products | -0.0018 |

[Full attribution record](../data/product/vintages/2026-12/c3b32e0774789b7860b1/shap.json)

## Random forest — 20th-to-20th

Baseline: **+0.0382 pp** · Forecast: **-0.151% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Liquefied petroleum gas (LPG) | Monthly price change | -0.0860 |
| Seamless steel pipe (219*6,20#) | Monthly price change | -0.0483 |
| Benzene (petroleum-derived,industrial grade) | Monthly price change | +0.0425 |
| Methanol (premium grade) | Monthly price change | -0.0360 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Monthly price change | -0.0308 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | +0.0278 |
| Diesel (0#China VI) | Monthly price change | -0.0254 |
| Electrolytic copper (1#) | Monthly price change | -0.0164 |

| Sector | Attribution (pp) |
|---|---:|
| Petroleum and natural gas | -0.1311 |
| Ferrous metals | -0.0634 |
| Coal and coke | +0.0490 |
| Non-ferrous metals | -0.0356 |
| Agricultural inputs | -0.0354 |
| Chemicals | +0.0147 |
| Building materials | +0.0061 |
| Forest products | +0.0039 |
| Agricultural products | +0.0028 |
| Non-metallic mineral products | -0.0004 |

[Full attribution record](../data/product/vintages/2026-12/65c287bba544f4acab9b/shap.json)

## XGBoost — 20th-to-20th

Baseline: **+0.0241 pp** · Forecast: **-0.185% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Sulfuric acid (98%) | Monthly price change | -0.0922 |
| Shanxi blended coal (5000 kcal/kg) | Monthly price change | +0.0697 |
| Liquefied petroleum gas (LPG) | Monthly price change | -0.0691 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | +0.0652 |
| Benzene (petroleum-derived,industrial grade) | Monthly price change | +0.0556 |
| Diesel (0#China VI) | Monthly price change | -0.0460 |
| Methanol (premium grade) | Monthly price change | -0.0332 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Monthly price change | -0.0287 |

| Sector | Attribution (pp) |
|---|---:|
| Coal and coke | +0.1749 |
| Petroleum and natural gas | -0.1413 |
| Chemicals | -0.0836 |
| Agricultural inputs | -0.0712 |
| Ferrous metals | -0.0561 |
| Non-ferrous metals | -0.0222 |
| Agricultural products | -0.0085 |
| Non-metallic mineral products | -0.0006 |
| Forest products | -0.0005 |
| Building materials | +0.0002 |

[Full attribution record](../data/product/vintages/2026-12/baec8084859683d91b33/shap.json)

## CatBoost — Two-survey period

Baseline: **+0.0143 pp** · Forecast: **-0.464% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Liquefied petroleum gas (LPG) | Monthly price change | -0.0757 |
| Electrolytic copper (1#) | Monthly price change | -0.0552 |
| Methanol (premium grade) | Monthly price change | -0.0481 |
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.0479 |
| Sulfuric acid (98%) | Monthly price change | -0.0355 |
| Steel angle (5#) | Monthly price change | -0.0302 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Monthly price change | -0.0283 |
| Hot-rolled steel sheet (3mm,Q235) | Monthly price change | -0.0258 |

| Sector | Attribution (pp) |
|---|---:|
| Chemicals | -0.1613 |
| Petroleum and natural gas | -0.0953 |
| Ferrous metals | -0.0861 |
| Non-ferrous metals | -0.0792 |
| Agricultural inputs | -0.0358 |
| Coal and coke | -0.0304 |
| Agricultural products | +0.0110 |
| Forest products | -0.0023 |
| Building materials | +0.0006 |
| Non-metallic mineral products | +0.0003 |

[Full attribution record](../data/product/vintages/2026-12/545aa9fac81c70e7db25/shap.json)

## HistGradientBoosting — Two-survey period

Baseline: **+0.0153 pp** · Forecast: **-0.368% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Liquefied petroleum gas (LPG) | Monthly price change | -0.1246 |
| PVC (SG5) | Monthly price change | +0.0628 |
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.0597 |
| Electrolytic copper (1#) | Monthly price change | -0.0590 |
| Steel angle (5#) | Monthly price change | -0.0490 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Monthly price change | -0.0482 |
| Shanxi blended coal (5000 kcal/kg) | Monthly price change | +0.0389 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | +0.0388 |

| Sector | Attribution (pp) |
|---|---:|
| Petroleum and natural gas | -0.1595 |
| Ferrous metals | -0.0928 |
| Agricultural inputs | -0.0839 |
| Coal and coke | +0.0832 |
| Non-ferrous metals | -0.0661 |
| Chemicals | -0.0536 |
| Agricultural products | -0.0225 |
| Forest products | +0.0059 |
| Building materials | +0.0041 |
| Non-metallic mineral products | +0.0023 |

[Full attribution record](../data/product/vintages/2026-12/cd2e179f0858abc759a0/shap.json)

## LightGBM — Two-survey period

Baseline: **+0.0159 pp** · Forecast: **-0.388% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Liquefied petroleum gas (LPG) | Monthly price change | -0.1288 |
| Electrolytic copper (1#) | Monthly price change | -0.0709 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | +0.0443 |
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.0428 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Monthly price change | -0.0426 |
| Diesel (0#China VI) | Monthly price change | -0.0408 |
| Shanxi blended coal (5000 kcal/kg) | Monthly price change | +0.0376 |
| Sulfuric acid (98%) | Monthly price change | -0.0356 |

| Sector | Attribution (pp) |
|---|---:|
| Petroleum and natural gas | -0.1786 |
| Coal and coke | +0.1038 |
| Non-ferrous metals | -0.0875 |
| Chemicals | -0.0817 |
| Agricultural inputs | -0.0734 |
| Ferrous metals | -0.0732 |
| Non-metallic mineral products | -0.0092 |
| Agricultural products | -0.0087 |
| Building materials | +0.0068 |
| Forest products | -0.0022 |

[Full attribution record](../data/product/vintages/2026-12/5ab9183b6d8e460589a7/shap.json)

## XGBoost — Two-survey period

Baseline: **+0.0155 pp** · Forecast: **-0.359% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Liquefied petroleum gas (LPG) | Monthly price change | -0.1188 |
| Electrolytic copper (1#) | Monthly price change | -0.0761 |
| Shanxi blended coal (5000 kcal/kg) | Monthly price change | +0.0496 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | +0.0492 |
| Sulfuric acid (98%) | Monthly price change | -0.0462 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Monthly price change | -0.0400 |
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.0391 |
| Standard blended coal (4500 kcal/kg) | Monthly price change | +0.0364 |

| Sector | Attribution (pp) |
|---|---:|
| Petroleum and natural gas | -0.1610 |
| Coal and coke | +0.1321 |
| Chemicals | -0.1056 |
| Non-ferrous metals | -0.0949 |
| Ferrous metals | -0.0705 |
| Agricultural inputs | -0.0640 |
| Agricultural products | -0.0096 |
| Non-metallic mineral products | -0.0034 |
| Building materials | +0.0033 |
| Forest products | -0.0010 |

[Full attribution record](../data/product/vintages/2026-12/a6ee77607fc9b9d5eff1/shap.json)

## CatBoost — Early month

Baseline: **+0.0294 pp** · Forecast: **-0.369% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.0790 |
| Electrolytic copper (1#) | Monthly price change | -0.0497 |
| Methanol (premium grade) | Monthly price change | -0.0494 |
| Liquefied petroleum gas (LPG) | Monthly price change | -0.0440 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Monthly price change | -0.0433 |
| Hot-rolled steel sheet (3mm,Q235) | Monthly price change | -0.0274 |
| Metallurgical coke (grade 2) | Monthly price change | -0.0262 |
| Diesel (0#China VI) | Monthly price change | -0.0210 |

| Sector | Attribution (pp) |
|---|---:|
| Chemicals | -0.1707 |
| Petroleum and natural gas | -0.0812 |
| Non-ferrous metals | -0.0706 |
| Agricultural inputs | -0.0535 |
| Ferrous metals | -0.0509 |
| Non-metallic mineral products | +0.0215 |
| Coal and coke | -0.0132 |
| Agricultural products | +0.0120 |
| Building materials | +0.0090 |
| Forest products | -0.0012 |

[Full attribution record](../data/product/vintages/2026-12/5ca71c8f39a51957e92d/shap.json)

## HistGradientBoosting — Early month

Baseline: **+0.0303 pp** · Forecast: **-0.318% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| PVC (SG5) | Monthly price change | +0.1133 |
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.1062 |
| Diesel (0#China VI) | Monthly price change | -0.0708 |
| Liquefied petroleum gas (LPG) | Monthly price change | -0.0671 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Monthly price change | -0.0501 |
| Methanol (premium grade) | Monthly price change | -0.0467 |
| Steel wire rod (Φ6.5mm,HPB300) | Monthly price change | -0.0361 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | +0.0352 |

| Sector | Attribution (pp) |
|---|---:|
| Petroleum and natural gas | -0.1722 |
| Agricultural inputs | -0.0792 |
| Chemicals | -0.0722 |
| Non-ferrous metals | -0.0487 |
| Coal and coke | +0.0454 |
| Ferrous metals | -0.0411 |
| Agricultural products | +0.0282 |
| Non-metallic mineral products | -0.0189 |
| Building materials | +0.0108 |
| Forest products | -0.0007 |

[Full attribution record](../data/product/vintages/2026-12/6904d828c9d95cfa7a3a/shap.json)

## LightGBM — Early month

Baseline: **+0.0292 pp** · Forecast: **-0.345% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.1092 |
| Liquefied petroleum gas (LPG) | Monthly price change | -0.0812 |
| PVC (SG5) | Monthly price change | +0.0770 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Monthly price change | -0.0585 |
| Methanol (premium grade) | Monthly price change | -0.0376 |
| Diesel (0#China VI) | Monthly price change | -0.0336 |
| Compound fertilizer (potassium-sulfate-based,NPK content 45%) | Monthly price change | -0.0313 |
| Cotton (lint,white cotton, grade 3) | Monthly price change | +0.0295 |

| Sector | Attribution (pp) |
|---|---:|
| Petroleum and natural gas | -0.1344 |
| Chemicals | -0.1177 |
| Agricultural inputs | -0.0958 |
| Ferrous metals | -0.0626 |
| Coal and coke | +0.0542 |
| Non-ferrous metals | -0.0363 |
| Agricultural products | +0.0330 |
| Non-metallic mineral products | -0.0165 |
| Building materials | +0.0054 |
| Forest products | -0.0038 |

[Full attribution record](../data/product/vintages/2026-12/cfd7a6cad0bf454cda77/shap.json)

## XGBoost — Early month

Baseline: **+0.0245 pp** · Forecast: **-0.349% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.0958 |
| Liquefied petroleum gas (LPG) | Monthly price change | -0.0883 |
| PVC (SG5) | Monthly price change | +0.0679 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Monthly price change | -0.0473 |
| Methanol (premium grade) | Monthly price change | -0.0434 |
| Diesel (0#China VI) | Monthly price change | -0.0420 |
| Seamless steel pipe (219*6,20#) | Monthly price change | -0.0389 |
| Paraffin wax (58#semi-refined) | Monthly price change | -0.0320 |

| Sector | Attribution (pp) |
|---|---:|
| Petroleum and natural gas | -0.1717 |
| Chemicals | -0.0983 |
| Ferrous metals | -0.0865 |
| Agricultural inputs | -0.0656 |
| Coal and coke | +0.0601 |
| Non-ferrous metals | -0.0335 |
| Agricultural products | +0.0286 |
| Non-metallic mineral products | -0.0173 |
| Building materials | +0.0148 |
| Forest products | -0.0044 |

[Full attribution record](../data/product/vintages/2026-12/909725b8dc189608029b/shap.json)

## CatBoost — Early + carry-in

Baseline: **+0.0265 pp** · Forecast: **-0.334% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.0933 |
| Methanol (premium grade) | Monthly price change | -0.0363 |
| Liquefied petroleum gas (LPG) | Monthly price change | -0.0355 |
| Liquefied petroleum gas (LPG) | Carry-in change | +0.0297 |
| Electrolytic copper (1#) | Monthly price change | -0.0236 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Monthly price change | -0.0231 |
| Metallurgical coke (grade 2) | Monthly price change | -0.0218 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Carry-in change | -0.0185 |

| Sector | Attribution (pp) |
|---|---:|
| Chemicals | -0.1650 |
| Agricultural inputs | -0.0530 |
| Ferrous metals | -0.0520 |
| Petroleum and natural gas | -0.0480 |
| Non-ferrous metals | -0.0380 |
| Coal and coke | -0.0152 |
| Agricultural products | +0.0069 |
| Non-metallic mineral products | +0.0034 |
| Building materials | +0.0010 |
| Forest products | -0.0008 |

[Full attribution record](../data/product/vintages/2026-12/5de02acdbb6664564d1d/shap.json)

## HistGradientBoosting — Early + carry-in

Baseline: **+0.0280 pp** · Forecast: **-0.192% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.1053 |
| Standard blended coal (4500 kcal/kg) | Carry-in change | +0.0645 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | +0.0596 |
| Liquefied petroleum gas (LPG) | Monthly price change | -0.0518 |
| Liquefied petroleum gas (LPG) | Carry-in change | +0.0407 |
| Diesel (0#China VI) | Monthly price change | -0.0393 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Carry-in change | -0.0351 |
| Methanol (premium grade) | Monthly price change | -0.0341 |

| Sector | Attribution (pp) |
|---|---:|
| Chemicals | -0.1569 |
| Coal and coke | +0.1195 |
| Agricultural inputs | -0.0898 |
| Petroleum and natural gas | -0.0682 |
| Ferrous metals | -0.0536 |
| Forest products | +0.0257 |
| Agricultural products | +0.0150 |
| Non-metallic mineral products | -0.0128 |
| Building materials | +0.0096 |
| Non-ferrous metals | -0.0082 |

[Full attribution record](../data/product/vintages/2026-12/8a28e1429f125e405b88/shap.json)

## LightGBM — Early + carry-in

Baseline: **+0.0276 pp** · Forecast: **-0.253% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.0935 |
| Diesel (0#China VI) | Monthly price change | -0.0633 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | +0.0510 |
| Methanol (premium grade) | Monthly price change | -0.0489 |
| Liquefied petroleum gas (LPG) | Monthly price change | -0.0442 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Monthly price change | -0.0427 |
| Liquefied petroleum gas (LPG) | Carry-in change | +0.0363 |
| PVC (SG5) | Monthly price change | +0.0287 |

| Sector | Attribution (pp) |
|---|---:|
| Chemicals | -0.1285 |
| Coal and coke | +0.1103 |
| Agricultural inputs | -0.1015 |
| Petroleum and natural gas | -0.0959 |
| Ferrous metals | -0.0593 |
| Non-ferrous metals | -0.0139 |
| Agricultural products | +0.0125 |
| Non-metallic mineral products | -0.0055 |
| Building materials | +0.0008 |
| Forest products | +0.0002 |

[Full attribution record](../data/product/vintages/2026-12/f29f514d0b842018c47f/shap.json)

## XGBoost — Early + carry-in

Baseline: **+0.0232 pp** · Forecast: **-0.325% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.1158 |
| Diesel (0#China VI) | Monthly price change | -0.0581 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | +0.0532 |
| PVC (SG5) | Monthly price change | +0.0445 |
| Methanol (premium grade) | Monthly price change | -0.0385 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Carry-in change | -0.0371 |
| Liquefied petroleum gas (LPG) | Monthly price change | -0.0340 |
| Sulfuric acid (98%) | Monthly price change | -0.0310 |

| Sector | Attribution (pp) |
|---|---:|
| Chemicals | -0.1589 |
| Coal and coke | +0.0918 |
| Agricultural inputs | -0.0830 |
| Petroleum and natural gas | -0.0791 |
| Ferrous metals | -0.0770 |
| Non-ferrous metals | -0.0267 |
| Non-metallic mineral products | -0.0153 |
| Agricultural products | +0.0043 |
| Forest products | -0.0041 |
| Building materials | +0.0002 |

[Full attribution record](../data/product/vintages/2026-12/f18b8450ce4cfbe5e74a/shap.json)
