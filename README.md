# Crop Yield Under Climate Risk

**Research project:** Crop yield dynamics under climate risk: compound heat and drought events in Europe

This project investigates how heat and soil-moisture deficits relate to regional cereal-yield variability in Europe, and whether geographically connected climate shocks are associated with more synchronised production shortfalls.

The repository is being developed as an independent, reproducible research project. Data availability, geographic comparability and the final empirical design will be documented before substantive results are reported.

## 1. Research motivation

Climate impacts on agriculture are often studied at the level of individual regions or crop seasons. However, agricultural production is connected across regions through trade, supply chains and shared weather systems. Climate shocks that affect several producing regions at the same time may therefore create risks that are not captured by looking at each region separately.

Heat and drought can also interact. High temperatures raise crop water demand, while low soil moisture limits the water available to plants. Their combined occurrence may be more damaging than either exposure considered in isolation.

This project will examine both regional yield responses and the spatial pattern of climate-related yield shortfalls.

## 2. Research questions

**Primary question**

How are compound hot and dry conditions associated with cereal-yield anomalies across European regions?

**Additional questions**

1. Do hot and dry conditions occurring together correspond to larger yield shortfalls than heat or dryness considered separately?
2. Do climate-related yield shortfalls occur simultaneously across multiple producing regions?
3. Does spatial synchronisation change the distribution of aggregate production shortfalls across the study area?
4. Do estimated relationships differ between crops, regions and stages of the growing season?

The scope and wording of these questions may change after the data audit and systematic literature review.

## 3. Provisional hypotheses

- **H1:** Higher heat exposure during the growing season is associated with more negative yield anomalies.
- **H2:** Soil-moisture deficits are associated with more negative yield anomalies.
- **H3:** Compound hot and dry conditions are associated with larger yield shortfalls than single-hazard exposure.
- **H4:** Yield shortfalls are not independent across regions; spatially connected climate events may coincide with more geographically widespread production losses.


## 4. Geographic, temporal and crop scope

The initial design will assess European regional data over approximately **2000–2023**, subject to verified data coverage and consistent definitions. The provisional primary crop pair is **common winter wheat and spelt (C1111)** and **grain maize and corn-cob-mix (C1500)**. These are operational Eurostat categories, not perfectly pure botanical categories.

### Primary crop 1: Common winter wheat and spelt (C1111)

This Eurostat category covers common winter wheat and spelt. It does not separate spelt from common wheat, so results must be interpreted for the combined statistical category. We select it because winter wheat is an important European cereal and has a distinct growing calendar: it is generally sown in autumn, develops through winter and spring, and is harvested in summer. This makes it useful for studying exposure to several stages of the annual climate cycle, including spring soil-moisture deficits and heat around flowering and grain filling. The exact exposure windows will be defined by region and supported by agronomic literature, rather than assuming one calendar fits all countries.

### Primary crop 2: Grain maize and corn-cob-mix (C1500)

This category covers maize harvested for grain, including corn-cob-mix under the Eurostat classification. It is selected because grain maize is an important European cereal with a growing season that is generally concentrated in the warmer part of the year. Heat and water availability during flowering and grain filling are therefore central exposures to investigate. The category is not a pure grain-maize series because corn-cob-mix is included; this limitation will be stated in the analysis and any interpretation.

### Categories retained for possible extensions

- **C1112 – Common spring wheat and spelt:** retain for a secondary analysis if coverage is adequate. Its spring sowing calendar differs from winter wheat, making it a useful comparison of seasonal exposure. It will not be pooled with C1111 in the main model.
- **G3000 – Green maize:** exclude from the primary analysis. It is grown mainly for silage and forage, rather than harvested for grain. Combining it with grain maize would mix different production outputs and potentially different harvest and yield measurement conventions.

The two primary categories provide a useful contrast between winter-sown wheat and warm-season grain maize, while keeping the main analysis focused on cereal production. These choices remain provisional until the regional coverage audit confirms sufficient and comparable production and harvested-area observations.

The initial geographic unit under consideration is **NUTS 1**. The final unit will depend on the resolution and consistency of crop statistics and climate data. Crop selection is provisional until the country-by-year-region coverage audit is complete.

Where crop production and harvested-area data are available at a finer regional level, aggregation will be performed using totals:

$$
\text{Yield}_{r,t} =
\frac{\text{Production}_{r,t}}
{\text{Harvested area}_{r,t}}
$$

Regional yields will not be calculated by taking an unweighted average of lower-level regional yields.

## 5. Data sources under assessment

| Source | Intended use | Status |
|---|---|---|
| [Eurostat regional crop statistics](https://ec.europa.eu/eurostat/web/agriculture/database) | Crop production, harvested area and derived yields | To be checked |
| [ERA5-Land](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-land) | Temperature, precipitation and soil-moisture indicators | To be checked |
| [E-OBS](https://www.ecad.eu/download/ensembles/download.php) | Independent gridded temperature and precipitation data for robustness checks | Optional |
| [Eurostat NUTS classification](https://ec.europa.eu/eurostat/web/nuts) | Regional boundaries and geographic harmonisation | To be checked |

Data will not be treated as available until the relevant files have been retrieved and their coverage, units, metadata and licensing have been verified. The source definitions, initial coverage information and extraction protocol are recorded in [the data inventory](docs/data_inventory.md).

## 6. Empirical strategy

The analysis will proceed in stages.

### Stage 1: Data audit and harmonisation

- Inspect regional crop-statistics coverage by country, crop and year.
- Check units, missing values, breaks in series and confidentiality flags.
- Identify changes in regional boundaries and NUTS classifications.
- Extract climate variables over crop-relevant growing seasons.
- Document spatial aggregation and temporal alignment decisions.

### Stage 2: Construct indicators

Potential climate indicators include:

- Heat exposure, using a documented absolute or locally defined percentile threshold.
- Soil-moisture deficit, defined relative to a historical reference distribution.
- Compound hot–dry exposure, requiring both conditions to occur within a defined period.
- Seasonal and sub-seasonal exposure measures to assess timing.

Yield anomalies will be constructed with a transparent detrending procedure. Alternative detrending choices will be assessed because the trend model can materially affect the anomaly series.

### Stage 3: Descriptive analysis

- Map crop coverage and missingness.
- Plot regional yield levels and anomalies.
- Compare climate exposure across crops and regions.
- Examine the timing and spatial extent of compound events.
- Describe correlations between regional yield anomalies.

### Stage 4: Econometric analysis

A baseline panel specification may take the form:

$$
y_{r,c,t} = \alpha_{r,c} + \lambda_{c,t}
+ \beta_1 H_{r,c,t}
+ \beta_2 D_{r,c,t}
+ \beta_3 (H_{r,c,t}D_{r,c,t})
+ \varepsilon_{r,c,t}
$$

where:

- $y_{r,c,t}$ is the yield anomaly in region $r$, for crop $c$, in year $t$;
- $H_{r,c,t}$ measures heat exposure;
- $D_{r,c,t}$ measures soil-moisture deficit;
- $\alpha_{r,c}$ denotes region-crop fixed effects;
- $\lambda_{c,t}$ denotes crop-year fixed effects.

The interaction coefficient will be interpreted carefully. The specification is an initial association model, not automatically a causal design. Standard errors, dependence across regions and alternative specifications will be considered explicitly.

### Stage 5: Spatial and aggregate production risk

If data quality supports it, the project will examine whether regional yield shortfalls cluster in space or time and how this affects aggregate production variability. Aggregation will use production weights where appropriate. Spatial dependence and common shocks will be distinguished from evidence of direct spillovers.

## 7. Originality and literature review

The broad relationship between heat, drought and crop yields is already well studied. This project will not claim that relationship as a novel contribution.

A more specific potential contribution is to investigate the relationship between **spatially synchronised hot–dry events, correlated regional yield shortfalls and aggregate European production risk**. Whether this is genuinely distinct from existing work remains to be established through a systematic literature review.

The review will record:
- Research question and geographic scope
- Crops and sample period
- Climate and agricultural datasets
- Definitions of heat, drought and compound events
- Statistical or econometric methods
- Main findings and limitations
- How the proposed analysis differs

Replication of an existing result, if undertaken, will be labelled as replication. New extensions will be clearly separated from reproduced methods and findings.

## 8. Reproducibility and research standards

- Keep raw data separate from processed data.
- Do not commit restricted or very large raw datasets.
- Record source URLs, access dates, licences and data versions.
- Make all cleaning and transformation steps explicit.
- Fix random seeds where stochastic procedures are used.
- Keep analysis scripts and notebooks executable from documented inputs.
- Report missing-data decisions and robustness checks.
- Cite all datasets, papers, software and methods.
- Do not report estimates until the underlying data and code have been checked.

## 9. Planned repository structure

\`\`\`text
CropYieldUnderClimateRisk/
├── README.md
├── CITATION.cff
├── LICENSE
├── .gitignore
├── config/
│   └── project.yml
├── data/
│   ├── raw/              # Not tracked in Git
│   ├── interim/          # Not tracked in Git
│   └── processed/        # Not tracked in Git
├── docs/
│   ├── data_inventory.md
│   ├── literature_review.md
│   └── research_log.md
├── notebooks/
├── src/
│   ├── data/
│   ├── climate/
│   ├── agriculture/
│   ├── analysis/
│   └── visualisation/
├── tests/
├── outputs/
│   ├── figures/
│   └── tables/
└── environment/
\`\`\`

This structure is a plan. Directories and scripts will be added as the workflow develops.

## 10. Immediate next steps

1. Build a data inventory for Eurostat crop statistics and ERA5-Land. See [the data inventory](docs/data_inventory.md) and the [Eurostat downloader](src/data/download_eurostat_crops.py).
2. Verify crop, regional and temporal coverage before fixing the sample.
3. Select a consistent regional classification and document any aggregation.
4. Complete a structured literature search focused on spatial synchronisation and aggregate production risk.
5. Download a small test sample and validate units, coordinates, missingness and time coverage.
6. Run the Eurostat downloader from the repository root after installing `requirements.txt`; inspect the resulting raw file and its flags before analysis.
7. Freeze the first reproducible data-processing pipeline.

## Project status

**Current stage:** Research design and data feasibility.

No empirical results have been produced yet. The sample period, crop selection, regional resolution and final contribution will be confirmed only after the data and literature audits.

---

*This repository is an independent research project. All external datasets and published methods will be credited to their original sources.*
