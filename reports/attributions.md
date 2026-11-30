# What drives the forecasts?

Target month: **2026-11**.

[Back to latest forecasts](README.md) · [Product definitions](../docs/PRODUCTS.md)

SHAP values are model attributions in percentage points, not causal economic contributions. Baseline plus all product attributions equals the model forecast. Correlated products can share attribution differently across models.

## CatBoost — 20th-to-20th

Baseline: **+0.0253 pp** · Forecast: **-0.396% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.0861 |
| Sulfuric acid (98%) | Monthly price change | -0.0828 |
| Liquefied petroleum gas (LPG) | Monthly price change | -0.0532 |
| Methanol (premium grade) | Monthly price change | -0.0409 |
| Urea (small prills [source spelling]) | Monthly price change | -0.0224 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | -0.0165 |
| Medium steel plate (20mm,Q235) | Monthly price change | -0.0146 |
| Electrolytic copper (1#) | Monthly price change | -0.0128 |

| Sector | Attribution (pp) |
|---|---:|
| Chemicals | -0.2435 |
| Coal and coke | -0.0448 |
| Petroleum and natural gas | -0.0398 |
| Ferrous metals | -0.0339 |
| Agricultural inputs | -0.0325 |
| Non-ferrous metals | -0.0219 |
| Agricultural products | -0.0110 |
| Non-metallic mineral products | +0.0098 |
| Forest products | -0.0036 |
| Building materials | -0.0003 |

[Full attribution record](../data/product/vintages/2026-11/96223c3f5df387d597eb/shap.json)

## HistGradientBoosting — 20th-to-20th

Baseline: **+0.0301 pp** · Forecast: **-0.155% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.1130 |
| Shanxi blended coal (5000 kcal/kg) | Monthly price change | +0.0968 |
| Sulfuric acid (98%) | Monthly price change | -0.0855 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | +0.0755 |
| Methanol (premium grade) | Monthly price change | -0.0646 |
| Ordinary Portland cement (P.O42.5bulk) | Monthly price change | +0.0556 |
| Seamless steel pipe (219*6,20#) | Monthly price change | -0.0402 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Monthly price change | -0.0373 |

| Sector | Attribution (pp) |
|---|---:|
| Chemicals | -0.2725 |
| Coal and coke | +0.1959 |
| Agricultural inputs | -0.0615 |
| Non-metallic mineral products | +0.0556 |
| Ferrous metals | -0.0492 |
| Agricultural products | -0.0272 |
| Forest products | -0.0252 |
| Non-ferrous metals | -0.0216 |
| Petroleum and natural gas | +0.0196 |
| Building materials | +0.0009 |

[Full attribution record](../data/product/vintages/2026-11/61fd32a8db3e7fbc3f30/shap.json)

## LightGBM — 20th-to-20th

Baseline: **+0.0306 pp** · Forecast: **-0.191% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.1044 |
| Sulfuric acid (98%) | Monthly price change | -0.0878 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | +0.0718 |
| Standard blended coal (4500 kcal/kg) | Monthly price change | +0.0552 |
| Methanol (premium grade) | Monthly price change | -0.0546 |
| Liquefied petroleum gas (LPG) | Monthly price change | -0.0527 |
| Ordinary Portland cement (P.O42.5bulk) | Monthly price change | +0.0432 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Monthly price change | -0.0371 |

| Sector | Attribution (pp) |
|---|---:|
| Chemicals | -0.2503 |
| Coal and coke | +0.1644 |
| Agricultural inputs | -0.0737 |
| Ferrous metals | -0.0498 |
| Non-metallic mineral products | +0.0432 |
| Non-ferrous metals | -0.0304 |
| Forest products | -0.0126 |
| Agricultural products | -0.0115 |
| Petroleum and natural gas | -0.0036 |
| Building materials | +0.0024 |

[Full attribution record](../data/product/vintages/2026-11/bba6ae7f477ba5fc169c/shap.json)

## Random forest — 20th-to-20th

Baseline: **+0.0382 pp** · Forecast: **-0.227% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.1014 |
| Liquefied petroleum gas (LPG) | Monthly price change | -0.0781 |
| Seamless steel pipe (219*6,20#) | Monthly price change | -0.0657 |
| Methanol (premium grade) | Monthly price change | -0.0397 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | +0.0288 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Monthly price change | -0.0272 |
| Sulfuric acid (98%) | Monthly price change | -0.0205 |
| Ordinary Portland cement (P.O42.5bulk) | Monthly price change | +0.0137 |

| Sector | Attribution (pp) |
|---|---:|
| Chemicals | -0.1527 |
| Ferrous metals | -0.0660 |
| Petroleum and natural gas | -0.0521 |
| Coal and coke | +0.0463 |
| Agricultural inputs | -0.0325 |
| Non-ferrous metals | -0.0161 |
| Non-metallic mineral products | +0.0137 |
| Agricultural products | -0.0100 |
| Building materials | +0.0071 |
| Forest products | -0.0026 |

[Full attribution record](../data/product/vintages/2026-11/40e9729aad8ec3c81043/shap.json)

## XGBoost — 20th-to-20th

Baseline: **+0.0241 pp** · Forecast: **-0.260% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.1088 |
| Sulfuric acid (98%) | Monthly price change | -0.0963 |
| Shanxi blended coal (5000 kcal/kg) | Monthly price change | +0.0667 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | +0.0660 |
| Liquefied petroleum gas (LPG) | Monthly price change | -0.0660 |
| Methanol (premium grade) | Monthly price change | -0.0462 |
| Ordinary Portland cement (P.O42.5bulk) | Monthly price change | +0.0399 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Monthly price change | -0.0364 |

| Sector | Attribution (pp) |
|---|---:|
| Chemicals | -0.2718 |
| Coal and coke | +0.1790 |
| Agricultural inputs | -0.0801 |
| Ferrous metals | -0.0454 |
| Non-metallic mineral products | +0.0399 |
| Agricultural products | -0.0373 |
| Petroleum and natural gas | -0.0364 |
| Non-ferrous metals | -0.0198 |
| Forest products | -0.0148 |
| Building materials | +0.0021 |

[Full attribution record](../data/product/vintages/2026-11/fd7867e6bbbc4a1abb7b/shap.json)

## CatBoost — Two-survey period

Baseline: **+0.0143 pp** · Forecast: **-0.372% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Liquefied petroleum gas (LPG) | Monthly price change | -0.0759 |
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.0754 |
| Methanol (premium grade) | Monthly price change | -0.0436 |
| Sulfuric acid (98%) | Monthly price change | -0.0355 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Monthly price change | -0.0283 |
| Hot-rolled steel sheet (3mm,Q235) | Monthly price change | -0.0258 |
| Metallurgical coke (grade 2) | Monthly price change | -0.0235 |
| Caustic soda (liquid,32%) | Monthly price change | -0.0155 |

| Sector | Attribution (pp) |
|---|---:|
| Chemicals | -0.1668 |
| Petroleum and natural gas | -0.0788 |
| Ferrous metals | -0.0555 |
| Agricultural inputs | -0.0358 |
| Coal and coke | -0.0314 |
| Non-ferrous metals | -0.0204 |
| Agricultural products | +0.0043 |
| Forest products | -0.0023 |
| Building materials | +0.0006 |
| Non-metallic mineral products | +0.0003 |

[Full attribution record](../data/product/vintages/2026-11/03d29760c8b32cbf50c5/shap.json)

## HistGradientBoosting — Two-survey period

Baseline: **+0.0153 pp** · Forecast: **-0.231% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Liquefied petroleum gas (LPG) | Monthly price change | -0.1123 |
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.0905 |
| Natural rubber (standard rubber SCRWF) | Monthly price change | -0.0649 |
| Diesel (0#China VI) | Monthly price change | +0.0608 |
| PVC (SG5) | Monthly price change | +0.0564 |
| Seamless steel pipe (219*6,20#) | Monthly price change | -0.0472 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | +0.0468 |
| Shanxi blended coal (5000 kcal/kg) | Monthly price change | +0.0449 |

| Sector | Attribution (pp) |
|---|---:|
| Chemicals | -0.1025 |
| Coal and coke | +0.1012 |
| Agricultural inputs | -0.0720 |
| Forest products | -0.0680 |
| Ferrous metals | -0.0615 |
| Petroleum and natural gas | -0.0458 |
| Building materials | +0.0145 |
| Non-ferrous metals | -0.0142 |
| Non-metallic mineral products | +0.0085 |
| Agricultural products | -0.0067 |

[Full attribution record](../data/product/vintages/2026-11/481b1877ce94555770e1/shap.json)

## LightGBM — Two-survey period

Baseline: **+0.0159 pp** · Forecast: **-0.211% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Liquefied petroleum gas (LPG) | Monthly price change | -0.1118 |
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.0802 |
| Sulfuric acid (98%) | Monthly price change | -0.0424 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | +0.0418 |
| Cotton (lint,white cotton, grade 3) | Monthly price change | -0.0398 |
| Shanxi blended coal (5000 kcal/kg) | Monthly price change | +0.0357 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Monthly price change | -0.0338 |
| Diesel (0#China VI) | Monthly price change | +0.0320 |

| Sector | Attribution (pp) |
|---|---:|
| Chemicals | -0.1154 |
| Coal and coke | +0.0997 |
| Petroleum and natural gas | -0.0817 |
| Agricultural inputs | -0.0652 |
| Agricultural products | -0.0351 |
| Ferrous metals | -0.0235 |
| Non-ferrous metals | -0.0182 |
| Non-metallic mineral products | +0.0119 |
| Building materials | +0.0094 |
| Forest products | -0.0083 |

[Full attribution record](../data/product/vintages/2026-11/9133217c4768685a9138/shap.json)

## XGBoost — Two-survey period

Baseline: **+0.0155 pp** · Forecast: **-0.166% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Liquefied petroleum gas (LPG) | Monthly price change | -0.1146 |
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.0614 |
| Shanxi blended coal (5000 kcal/kg) | Monthly price change | +0.0558 |
| Diesel (0#China VI) | Monthly price change | +0.0540 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | +0.0516 |
| Sulfuric acid (98%) | Monthly price change | -0.0460 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Monthly price change | -0.0378 |
| Standard blended coal (4500 kcal/kg) | Monthly price change | +0.0364 |

| Sector | Attribution (pp) |
|---|---:|
| Coal and coke | +0.1461 |
| Chemicals | -0.1192 |
| Agricultural inputs | -0.0601 |
| Petroleum and natural gas | -0.0600 |
| Ferrous metals | -0.0497 |
| Non-ferrous metals | -0.0316 |
| Non-metallic mineral products | +0.0218 |
| Forest products | -0.0191 |
| Agricultural products | -0.0155 |
| Building materials | +0.0062 |

[Full attribution record](../data/product/vintages/2026-11/8e1967a4a8db19ac2c17/shap.json)

## CatBoost — Early month

Baseline: **+0.0294 pp** · Forecast: **-0.152% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.0784 |
| Diesel (0#China VI) | Monthly price change | +0.0304 |
| Hot-rolled steel sheet (3mm,Q235) | Monthly price change | -0.0296 |
| Methanol (premium grade) | Monthly price change | -0.0287 |
| Metallurgical coke (grade 2) | Monthly price change | -0.0276 |
| Cotton (lint,white cotton, grade 3) | Monthly price change | -0.0269 |
| Shanxi premium blended coal (5500 kcal/kg) | Monthly price change | +0.0198 |
| Seamless steel pipe (219*6,20#) | Monthly price change | +0.0168 |

| Sector | Attribution (pp) |
|---|---:|
| Chemicals | -0.1399 |
| Ferrous metals | -0.0390 |
| Petroleum and natural gas | +0.0374 |
| Agricultural inputs | -0.0210 |
| Non-ferrous metals | -0.0205 |
| Agricultural products | -0.0198 |
| Non-metallic mineral products | +0.0158 |
| Building materials | +0.0090 |
| Forest products | -0.0036 |
| Coal and coke | -0.0000 |

[Full attribution record](../data/product/vintages/2026-11/0aab3f1f9773c8f9b23a/shap.json)

## HistGradientBoosting — Early month

Baseline: **+0.0303 pp** · Forecast: **+0.113% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| PVC (SG5) | Monthly price change | +0.1286 |
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.0894 |
| Diesel (0#China VI) | Monthly price change | +0.0751 |
| Methanol (premium grade) | Monthly price change | -0.0428 |
| Liquefied petroleum gas (LPG) | Monthly price change | +0.0387 |
| Steel wire rod (Φ6.5mm,HPB300) | Monthly price change | -0.0332 |
| Ordinary Portland cement (P.O42.5bulk) | Monthly price change | +0.0305 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Monthly price change | -0.0302 |

| Sector | Attribution (pp) |
|---|---:|
| Petroleum and natural gas | +0.1341 |
| Agricultural inputs | -0.0571 |
| Coal and coke | +0.0513 |
| Chemicals | -0.0326 |
| Non-metallic mineral products | +0.0305 |
| Non-ferrous metals | -0.0245 |
| Agricultural products | -0.0162 |
| Ferrous metals | -0.0134 |
| Building materials | +0.0110 |
| Forest products | -0.0007 |

[Full attribution record](../data/product/vintages/2026-11/10eb8443cf321ee0dc3d/shap.json)

## LightGBM — Early month

Baseline: **+0.0292 pp** · Forecast: **+0.132% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| PVC (SG5) | Monthly price change | +0.0904 |
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.0895 |
| Diesel (0#China VI) | Monthly price change | +0.0722 |
| Ordinary Portland cement (P.O42.5bulk) | Monthly price change | +0.0491 |
| Cotton (lint,white cotton, grade 3) | Monthly price change | -0.0439 |
| Liquefied petroleum gas (LPG) | Monthly price change | +0.0351 |
| Compound fertilizer (potassium-sulfate-based,NPK content 45%) | Monthly price change | -0.0333 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | +0.0287 |

| Sector | Attribution (pp) |
|---|---:|
| Petroleum and natural gas | +0.1189 |
| Coal and coke | +0.0776 |
| Chemicals | -0.0575 |
| Non-metallic mineral products | +0.0491 |
| Agricultural inputs | -0.0451 |
| Agricultural products | -0.0264 |
| Non-ferrous metals | -0.0222 |
| Ferrous metals | +0.0089 |
| Forest products | -0.0059 |
| Building materials | +0.0049 |

[Full attribution record](../data/product/vintages/2026-11/6431f9b276397963b487/shap.json)

## XGBoost — Early month

Baseline: **+0.0245 pp** · Forecast: **+0.106% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| PVC (SG5) | Monthly price change | +0.1094 |
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.1007 |
| Diesel (0#China VI) | Monthly price change | +0.0736 |
| Ordinary Portland cement (P.O42.5bulk) | Monthly price change | +0.0383 |
| Methanol (premium grade) | Monthly price change | -0.0346 |
| Cotton (lint,white cotton, grade 3) | Monthly price change | -0.0333 |
| Seamless steel pipe (219*6,20#) | Monthly price change | -0.0272 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | +0.0271 |

| Sector | Attribution (pp) |
|---|---:|
| Petroleum and natural gas | +0.1098 |
| Coal and coke | +0.0759 |
| Agricultural inputs | -0.0470 |
| Chemicals | -0.0435 |
| Ferrous metals | -0.0390 |
| Non-metallic mineral products | +0.0383 |
| Non-ferrous metals | -0.0183 |
| Building materials | +0.0136 |
| Forest products | -0.0051 |
| Agricultural products | -0.0035 |

[Full attribution record](../data/product/vintages/2026-11/7c4c5bde69c127a6cbde/shap.json)

## CatBoost — Early + carry-in

Baseline: **+0.0265 pp** · Forecast: **-0.218% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.0936 |
| Cotton (lint,white cotton, grade 3) | Carry-in change | -0.0576 |
| Methanol (premium grade) | Monthly price change | -0.0305 |
| Seamless steel pipe (219*6,20#) | Monthly price change | +0.0288 |
| Steel angle (5#) | Monthly price change | +0.0265 |
| Cotton (lint,white cotton, grade 3) | Monthly price change | -0.0234 |
| Diesel (0#China VI) | Monthly price change | +0.0233 |
| Metallurgical coke (grade 2) | Monthly price change | -0.0218 |

| Sector | Attribution (pp) |
|---|---:|
| Chemicals | -0.1611 |
| Agricultural products | -0.0647 |
| Agricultural inputs | -0.0274 |
| Non-ferrous metals | -0.0163 |
| Non-metallic mineral products | +0.0107 |
| Ferrous metals | +0.0101 |
| Petroleum and natural gas | +0.0032 |
| Building materials | +0.0031 |
| Coal and coke | -0.0011 |
| Forest products | -0.0008 |

[Full attribution record](../data/product/vintages/2026-11/8e4a2300fa33efa43ecf/shap.json)

## HistGradientBoosting — Early + carry-in

Baseline: **+0.0280 pp** · Forecast: **-0.006% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.0936 |
| Diesel (0#China VI) | Monthly price change | +0.0720 |
| Standard blended coal (4500 kcal/kg) | Carry-in change | +0.0532 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | +0.0454 |
| Methanol (premium grade) | Monthly price change | -0.0362 |
| Cotton (lint,white cotton, grade 3) | Monthly price change | -0.0351 |
| Steel angle (5#) | Monthly price change | +0.0347 |
| Peanuts (oilseed kernels) | Carry-in change | +0.0314 |

| Sector | Attribution (pp) |
|---|---:|
| Chemicals | -0.1446 |
| Coal and coke | +0.0943 |
| Petroleum and natural gas | +0.0686 |
| Agricultural inputs | -0.0456 |
| Non-metallic mineral products | +0.0198 |
| Ferrous metals | -0.0133 |
| Non-ferrous metals | -0.0125 |
| Building materials | +0.0099 |
| Forest products | -0.0075 |
| Agricultural products | -0.0030 |

[Full attribution record](../data/product/vintages/2026-11/801031cb3436d45c20ac/shap.json)

## LightGBM — Early + carry-in

Baseline: **+0.0276 pp** · Forecast: **-0.007% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.0962 |
| Diesel (0#China VI) | Monthly price change | +0.0931 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | +0.0510 |
| Cotton (lint,white cotton, grade 3) | Monthly price change | -0.0396 |
| Methanol (premium grade) | Monthly price change | -0.0381 |
| Steel angle (5#) | Monthly price change | +0.0324 |
| Ordinary Portland cement (P.O42.5bulk) | Monthly price change | +0.0290 |
| Glyphosate herbicide (glyphosate,95%technical grade) | Carry-in change | -0.0256 |

| Sector | Attribution (pp) |
|---|---:|
| Chemicals | -0.1300 |
| Coal and coke | +0.1146 |
| Petroleum and natural gas | +0.0882 |
| Agricultural inputs | -0.0774 |
| Non-metallic mineral products | +0.0290 |
| Agricultural products | -0.0274 |
| Non-ferrous metals | -0.0146 |
| Ferrous metals | -0.0133 |
| Forest products | -0.0077 |
| Building materials | +0.0037 |

[Full attribution record](../data/product/vintages/2026-11/cb85b80e901a8ba7dc1d/shap.json)

## XGBoost — Early + carry-in

Baseline: **+0.0232 pp** · Forecast: **+0.029% MoM**

| Product | Feature | Attribution (pp) |
|---|---|---:|
| Benzene (petroleum-derived,industrial grade) | Monthly price change | -0.1028 |
| Diesel (0#China VI) | Monthly price change | +0.0901 |
| Datong blended coal (5800 kcal/kg) | Monthly price change | +0.0474 |
| Methanol (premium grade) | Monthly price change | -0.0468 |
| PVC (SG5) | Monthly price change | +0.0422 |
| Steel angle (5#) | Monthly price change | +0.0389 |
| Peanuts (oilseed kernels) | Carry-in change | +0.0308 |
| Cotton (lint,white cotton, grade 3) | Monthly price change | -0.0266 |

| Sector | Attribution (pp) |
|---|---:|
| Chemicals | -0.1276 |
| Coal and coke | +0.1055 |
| Petroleum and natural gas | +0.0811 |
| Agricultural inputs | -0.0563 |
| Non-metallic mineral products | +0.0257 |
| Non-ferrous metals | -0.0195 |
| Ferrous metals | -0.0062 |
| Forest products | -0.0041 |
| Agricultural products | +0.0037 |
| Building materials | +0.0034 |

[Full attribution record](../data/product/vintages/2026-11/98ebe0be1a47eebcbaf4/shap.json)
