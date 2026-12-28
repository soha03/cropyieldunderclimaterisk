# Data inventory and collection protocol

**Project:** Crop Yield Under Climate Risk  
**Status:** Initial source verification; no raw observations have yet been downloaded into this repository.  
**Target study period:** 2000–2023, subject to crop-region coverage.

## 1. Agricultural outcome data: Eurostat

### Main dataset

- **Dataset code:** `apro_cpshr`
- **Title:** Crop production in EU standard humidity by NUTS 2 region
- **Official table:** https://ec.europa.eu/eurostat/databrowser/view/apro_cpshr/default/table
- **DOI:** https://doi.org/10.2908/apro_cpshr
- **Frequency:** Annual
- **Published time coverage:** 2000–2025
- **Geography:** Regional NUTS data. Eurostat metadata states that regional crop figures may be available at NUTS 1 and NUTS 2; Germany is available only at NUTS 1.
- **Important qualification:** The dataset title says NUTS 2, but the reporting geography must be inspected row by row. Do not assume all countries or all years have NUTS 2 observations.

Eurostat metadata:
https://ec.europa.eu/eurostat/cache/metadata/EN/apro_cp_esms.htm

### Variables required

| Concept | Eurostat variable / label | Published unit | Use |
|---|---|---|---|
| Area | Area (sown/harvested/production) | Thousand hectares | Denominator / coverage check |
| Harvested production | Harvested production in EU standard humidity | Thousand tonnes | Numerator |
| Yield | Yield in EU standard humidity | Tonnes per hectare | Cross-check and possible outcome |
| Data quality | Observation status / flags | Categorical flags | Identify estimates, breaks, confidential or other flagged values |

For annual arable crops, Eurostat describes the area as sown area under the post-2025 SAIO framework. Before the 2025 reference year, the pre-SAIO area concept was generally area under cultivation, meaning area actually harvested. This definition change must be considered when building a long time series. The 2025 observation should not automatically be merged with earlier years without checking the metadata and series breaks.

### Primary crop categories

| Code | Eurostat label | Role | Decision |
|---|---|---|---|
| C1111 | Common winter wheat and spelt | Primary crop 1 | Collect |
| C1500 | Grain maize and corn-cob-mix | Primary crop 2 | Collect |
| C1112 | Common spring wheat and spelt | Secondary comparison | Collect for coverage audit; not main model initially |
| G3000 | Green maize | Forage crop | Exclude from primary analysis |

These are Eurostat crop classification categories. C1111 includes spelt and does not isolate it from common winter wheat. C1500 includes corn-cob-mix as well as grain maize.

### Initial extraction period

Extract 2000–2023 for the primary and secondary crop codes. Keep all available regional observations initially. Do not filter to a preselected list of countries before checking coverage.

The first extraction should include all available values for:
- C1111
- C1112
- C1500

For each crop, retain:
- geography code and label
- year
- area
- harvested production
- published yield, if available
- all observation flags
- crop code and label
- unit / structure code

Do not replace missing values or flags with zero. Preserve the original Eurostat values and flags in the raw layer.

## 2. Climate data: ERA5-Land

- **Product:** ERA5-Land hourly data from 1950 to present
- **Official product page:** https://cds.climate.copernicus.eu/datasets/reanalysis-era5-land
- **Provider:** Copernicus Climate Change Service / ECMWF
- **Potential variables:** 2 m air temperature, total precipitation, and soil-water variables.
- **Intended use:** Construct regional growing-season heat and soil-moisture exposure indicators.

The exact soil-moisture variable, depth and aggregation method are not yet fixed. Soil moisture is depth-dependent; the selected layer must have a clear agronomic interpretation and be consistent across the sample.

The initial climate extraction should cover a buffer around the agricultural sample and a sufficiently broad calendar window to capture the full growing cycle, including the preceding autumn for winter wheat. Spatial aggregation will use crop-region boundaries and a documented area-weighting method.

## 3. Crop calendars and growing-season definitions

Annual harvest-year statistics do not provide the exact dates of crop development. Climate exposure windows must therefore be obtained separately.

The project will identify crop-calendar sources for:
- winter wheat: autumn establishment, winter dormancy/development, spring growth, flowering and grain filling;
- spring wheat: spring establishment and subsequent development;
- grain maize: spring planting, vegetative growth, flowering and grain filling.

The final windows should be crop- and region-specific where reliable information permits. A single fixed calendar for all Europe is not acceptable as the only specification.

Candidate sources to investigate include JRC MARS crop monitoring and crop-calendar publications, national agricultural statistics and peer-reviewed agronomic studies. Record the source, geographic scope, crop definition and calendar period for each window.

## 4. Geographic harmonisation

Eurostat's regional crop data are not guaranteed to be consistently NUTS 2 for every country. Germany is reported at NUTS 1 in the regional metadata.

Procedure:
1. Inspect the NUTS level and code for every geography in the crop dataset.
2. Select a common target geography after reviewing the coverage.
3. Where finer regions are aggregated, sum production and area separately.
4. Calculate aggregate yield as total production divided by total area.
5. Never take a simple arithmetic mean of regional yields.
6. Record NUTS vintage and boundary changes; use correspondence tables or stable geographic aggregation where needed.

```math
Y_{R,t} = \frac{\sum_{r \in R} P_{r,t}}{\sum_{r \in R} A_{r,t}}
```

where (P_{r,t}) is harvested production and (A_{r,t}) is the corresponding area.

## 5. Initial quality checks

The first data audit must report:

- number of observations by crop, country, region and year;
- first and last available year for each crop-region series;
- missingness in area, production and yield;
- observation flags and confidentiality markers;
- zero and implausible values;
- unit consistency;
- whether published yield agrees with production divided by area, allowing for rounding;
- regional level (NUTS 1 / NUTS 2) and NUTS vintage;
- changes in definitions and breaks in the series.

A zero production value is not automatically equivalent to missing data. Each case must be checked against the area, flags and metadata.

## 6. Decisions still open

| Decision | Current position | Evidence needed |
|---|---|---|
| Study period | 2000–2023 target | Crop-region completeness |
| Main wheat category | C1111 | Coverage by country and region |
| Main maize category | C1500 | Coverage by country and region |
| Spring wheat | C1112 secondary | Coverage and comparability |
| Regional unit | NUTS 1 or harmonised regional level | Geography audit |
| Soil moisture | ERA5-Land soil-water layer(s) | Agronomic rationale and sensitivity checks |
| Growing-season windows | Crop- and region-specific | Agronomic calendar sources |

## 7. Source references

1. Eurostat, *Crop production (apro_cp) reference metadata*: https://ec.europa.eu/eurostat/cache/metadata/EN/apro_cp_esms.htm
2. Eurostat, *Crop production in EU standard humidity by NUTS 2 region* (`apro_cpshr`): https://ec.europa.eu/eurostat/databrowser/view/apro_cpshr/default/table
3. Copernicus Climate Change Service, *ERA5-Land hourly data*: https://cds.climate.copernicus.eu/datasets/reanalysis-era5-land

**Reproducibility note:** This inventory records verified dataset metadata and the planned extraction. It does not claim that raw data have already been downloaded or that all crop-region-year combinations are available.
