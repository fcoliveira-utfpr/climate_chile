<div align="center">

<a href="https://fcoliveira-utfpr.github.io/climate_chile/"><img src="assets/banner.svg" alt="ClimaTec CL — Climate classifications of Chile" width="100%"></a>

# 🇨🇱 ClimaTec CL

### Chile's climate, pixel by pixel and commune by commune

<a href="https://fcoliveira-utfpr.github.io/climate_chile/"><img src="https://img.shields.io/badge/%F0%9F%8C%90%20OPEN%20THE%20SITE-0039A6?style=for-the-badge" alt="Open the site"></a>
<a href="https://fcoliveira-utfpr.github.io/climate_chile/?secao=atlas"><img src="https://img.shields.io/badge/%F0%9F%93%9A%20ATLAS-FFFFFF?style=for-the-badge" alt="Atlas"></a>
<a href="https://fcoliveira-utfpr.github.io/climate_chile/mapa.html?sistema=koppen"><img src="https://img.shields.io/badge/%F0%9F%97%BA%EF%B8%8F%20MAPS-D52B1E?style=for-the-badge" alt="Maps"></a>

![Visits](https://komarev.com/ghpvc/?username=fcoliveira-utfpr&repo=climate_chile&label=Visits&color=0039A6&style=flat)
[![agrometeorologiapy](https://img.shields.io/badge/agrometeorologiapy-%E2%89%A5%200.3.0-0039A6.svg)](https://github.com/fcoliveira-utfpr/agrometeorologiapy)
[![Data: CHELSA V2.1](https://img.shields.io/badge/data-CHELSA%20V2.1-D52B1E.svg)](https://chelsa-climate.org/)
[![Period](https://img.shields.io/badge/normal-1991%E2%80%932020-0039A6.svg)](#-methodology)
[![Languages](https://img.shields.io/badge/languages-ES%20%C2%B7%20PT%20%C2%B7%20EN-D52B1E.svg)](#-languages)

| 🌧️ **Köppen-Geiger** | 💧 **Thornthwaite** | 🌳 **Holdridge** |
|:---:|:---:|:---:|
| 17 classes | 9 moisture classes | 27 life zones |
| [Open map →](https://fcoliveira-utfpr.github.io/climate_chile/mapa.html?sistema=koppen) | [Open map →](https://fcoliveira-utfpr.github.io/climate_chile/mapa.html?sistema=thornthwaite) | [Open map →](https://fcoliveira-utfpr.github.io/climate_chile/mapa.html?sistema=holdridge) |

</div>

Climate classifications of **Köppen-Geiger**, **Thornthwaite** and **Holdridge life zones** for continental
Chile, computed at each ~1 km pixel (≈ 1.13 million pixels) from the **1991–2020** climatological normals of
**CHELSA V2.1**, using the [`agrometeorologiapy`](https://github.com/fcoliveira-utfpr/agrometeorologiapy) library,
and summarized by **commune (comuna)** (343) and **region** (16). This is the Chilean version of
[ClimaTec AR — climate_argentina](https://fcoliveira-utfpr.github.io/climate_argentina/),
[ClimaTec PY — climate_paraguay](https://fcoliveira-utfpr.github.io/climate_paraguay/) and
[ClimaTec Data — climas_brasil](https://fcoliveira-utfpr.github.io/climas_brasil/), with the same methodology.

> **Coverage.** Continental Chile, including Chiloé, the Patagonian archipelagos and Chilean Tierra del Fuego.
> Oceanic insular Chile (Rapa Nui, Juan Fernández, Desventuradas, Salas y Gómez) is not included: these are small
> islands 600–3,700 km off the coast, where CHELSA is unreliable. The Chilean Antarctic Territory is not included either.

<p align="center"><img src="assets/divisor.svg" width="100%" height="12" alt=""></p>

## 📑 Contents

- [What the site offers](#️-what-the-site-offers)
- [Main results](#-main-results)
- [File structure](#-file-structure)
- [Data format](#-data-format)
- [Methodology](#-methodology)
- [Validation and uncertainty](#-validation-and-uncertainty)
- [Reproducing the processing](#-reproducing-the-processing)
- [Languages](#-languages)
- [Local use](#-local-use)
- [Data sources and references](#-data-sources-and-references)
- [Authorship](#-authorship)

<p align="center"><img src="assets/divisor.svg" width="100%" height="12" alt=""></p>

## 🗺️ What the site offers

| Page | Content |
|---|---|
| [Home](https://fcoliveira-utfpr.github.io/climate_chile/) | Introduction, **Maps** and **Atlas** tabs |
| [Köppen-Geiger](https://fcoliveira-utfpr.github.io/climate_chile/mapa.html?sistema=koppen) | Interactive map of the Köppen-Geiger classification |
| [Thornthwaite](https://fcoliveira-utfpr.github.io/climate_chile/mapa.html?sistema=thornthwaite) | Moisture, seasonal variation, thermal efficiency and summer concentration |
| [Holdridge](https://fcoliveira-utfpr.github.io/climate_chile/mapa.html?sistema=holdridge) | Holdridge life zones |

On each map:

- **pixel-by-pixel** classification (~1 km) with commune and region boundaries overlaid;
- filters by **region** and **commune**, and an **opacity** control;
- when clicking a commune: **all climates in the commune** with the % of area of each, **climate indices**,
  **interannual stability** of the class, **monthly climograph** (precipitation, PET and mean temperature) and **CSV** download;
- **climate at the clicked point**, read from the ~1 km layer (for Thornthwaite, the full climate type of the point);
- direct link to a commune and to a point: `mapa.html?sistema=koppen&comuna=CHL.14.5.31_1&ponto=-33.45,-70.66`
  (GADM `GID_3` code; latitude, longitude).

The **Atlas** brings together 25 national maps (classifications, climatological variables, validation, stability and
sensitivity), in all three languages. Because Chile is ~10° wide and ~39° long, every map is drawn as three
latitude bands side by side (North 17°–30.3° S, Centre 30.3°–43.7° S, South 43.7°–57° S) at the same scale.

<p align="center"><img src="assets/divisor.svg" width="100%" height="12" alt=""></p>

## 📊 Main results

Percentage of the country's continental area (unfiltered classification):

| Classification | Result |
|---|---|
| 🌧️ **Köppen-Geiger** | ET 27.8% · BWk 18.6% · Csb 15.3% · Cfb 14.2% · Cfc 8.3% · BSk 7.3% · BWh 5.0% · Dsc 1.0% · EF 0.8% · Csa 0.7% · Csc 0.5% · others < 0.5% |
| 💧 **Thornthwaite** (moisture, AWC = 100 mm) | E 36.1% · A 35.1% · D 9.2% · C1 4.9% · B3 3.2% · B4 3.0% · B2 3.0% · C2 2.9% · B1 2.7% |
| 🌳 **Holdridge** (Holdridge PET) | Boreal rain forest 14.1% · Warm temperate desert 13.4% · Cool temperate rain forest 12.6% · Cool temperate wet forest 7.8% · Subpolar rain tundra 5.6% · Subtropical desert 5.0% · 21 other zones |

The country is split between two extremes of moisture — the hyperarid Atacama and Altiplano in the north
(Thornthwaite E, 36% of the area) and the perhumid southern Andes, channels and fjords (A, 35%) — with the
Mediterranean centre (Csb/Csa) in between. ET covers the high Andes and the cold, windswept outer archipelagos of
Patagonia, where the warmest month stays below 10 °C; EF (0.8%) appears only on the highest parts of the Patagonian Ice Fields, which Holdridge maps as polar ice (3.3%).

| City | Köppen | Thornthwaite | Holdridge | T (°C) | P (mm) |
|---|---|---|---|---|---|
| Arica | BWh | EdA′a′ | Subtropical desert | 18.8 | 28 |
| Iquique | BWk | EdA′a′ | Warm temperate desert | 17.7 | 23 |
| Calama | BWk | EdA′a′ | Warm temperate desert | 14.7 | 25 |
| Antofagasta | BWk | EdA′a′ | Warm temperate desert | 16.0 | 43 |
| Copiapó | BWh | EdA′a′ | Subtropical desert | 19.0 | 25 |
| La Serena | BWk | EdA′a′ | Warm temperate desert | 15.3 | 112 |
| Valparaíso | Csb | DsA′a′ | Warm temperate dry forest | 13.9 | 502 |
| Santiago | Csa | DsA′a′ | Warm temperate dry forest | 15.9 | 502 |
| Talca | Csb | C1s2A′a′ | Warm temperate dry forest | 14.6 | 734 |
| Concepción | Csb | B2s2B′4a′ | Warm temperate moist forest | 13.3 | 1,386 |
| Temuco | Csb | B3sB′3a′ | Cool temperate wet forest | 11.8 | 1,483 |
| Valdivia | Cfb | B3sB′4a′ | Cool temperate wet forest | 11.9 | 1,647 |
| Puerto Montt | Cfb | ArB′3a′ | Cool temperate wet forest | 11.5 | 1,992 |
| Coyhaique | Cfb | B2sB′3a′ | Cool temperate wet forest | 8.3 | 1,234 |
| Punta Arenas | Cfc | C1dB′1a′ | Cool temperate moist forest | 6.5 | 464 |
| Puerto Williams | Cfc | C1dB′2a′ | Boreal wet forest | 5.5 | 696 |

T and P: CHELSA 1991–2020 normal at the city pixel (nearest classified pixel for coastal cities).

> ⚠️ With CHELSA's Penman-Monteith PET, Thornthwaite's thermal efficiency is megathermal (A′) in 44.9% of the
> country — the whole north and centre, including the cool Pacific coast. Thermal differentiation (B′ and C′) appears
> only in the south and the Andes. As in Argentina, Paraguay and Brazil, the useful information of the Thornthwaite
> system is in the moisture class and the subtype. Summer concentration is a′ everywhere.

<p align="center"><img src="assets/divisor.svg" width="100%" height="12" alt=""></p>

## 📦 File structure

```
climate_chile/
│
├── 🌐 Pages
│   ├── index.html                       # home, Maps (iframes) and Atlas (gallery) tabs
│   └── mapa.html                        # interactive map: ?sistema=koppen|thornthwaite|holdridge
│                                        #   &lang=es|pt|en  &comuna=<GID_3>  &ponto=<lat,lon>
├── ⚙️ assets/                           # i18n.js, comum.js, banner.svg, divisor.svg
│
├── 📊 dados/                            # data that feeds the maps
│   ├── comunas.geojson                  # 343 communes (GADM 4.1, simplified ~300 m)
│   ├── regiones.geojson                 # 16 regions (drawing only)
│   ├── comunas_koppen.csv               # majority class + Köppen variables per commune
│   ├── comunas_thornthwaite.csv         # climate type + water balance indices per commune
│   ├── comunas_holdridge.csv            # life zone + biotemperature and PET/P ratio per commune
│   ├── mensal_comunas.json              # 1991-2020 monthly normal per commune (tas, pr, pet)
│   ├── composicao_comunas.json          # % of area of each climate in each commune, per layer
│   ├── legendas.json                    # code → color and class name (es/pt/en)
│   ├── camadas.json                     # path and geographic bounds of each PNG layer
│   └── camadas/                         # pixel-by-pixel classification (indexed PNG, Web Mercator)
│
├── 📚 atlas/                            # atlas.json + 25 figures in es/ pt/ en/
│
└── 🐍 processamento/                    # full processing chain (Python)
    ├── config.py · classif.py           # settings and vectorized classification helpers
    ├── p00_externos.py                  # GADM, GHCN-Daily, GSOD, Beck et al. (2023), TerraClimate, RESOLVE, CR2MET
    ├── p01_baixar_chelsa.py             # CHELSA V2.1 monthly download (COG window reads)
    ├── p02_normal.py                    # 1991-2020 normals
    ├── p03_limites.py                   # GADM boundaries (clipped to continental Chile) and rasterized communes
    ├── p04_classificar.py               # Köppen, Thornthwaite and Holdridge per pixel
    ├── p05_estabilidade.py              # annual climate types and interannual stability
    ├── p06_unidades.py                  # commune tables, composition and monthly normals
    ├── p07_camadas.py                   # 3x3 mode filter, Web Mercator PNG layers
    ├── p08_validacao.py                 # stations, Beck et al. (2023), TerraClimate, sensitivity, ecoregions
    ├── p08b_cr2met.py                   # comparison with CR2MET v2.5 (gridded product for Chile)
    ├── p09_atlas.py                     # atlas figures (es/pt/en)
    └── executar_tudo.py                 # runs the chain (python executar_tudo.py [first_step])
```

The heavy intermediate data (monthly CHELSA clips, normals, classification GeoTIFFs) are not versioned: they are
published as assets of the repository [Releases](https://github.com/fcoliveira-utfpr/climate_chile/releases).

<p align="center"><img src="assets/divisor.svg" width="100%" height="12" alt=""></p>

## 🧾 Data format

All CSV files have one row per commune and share the columns `id` (GADM code `GID_3`), `region`, `provincia` and
`comuna`. `pct_area` is the percentage of the commune's area covered by the majority class and `estabilidad` the
mean interannual stability of the class (%). Decimal separator: dot.

| File | Specific columns |
|---|---|
| `comunas_koppen.csv` | `koppen` (e.g. `Csb`), `koppen_id` (1–31), `t_anual`, `t_mes_frio`, `t_mes_quente` (°C), `p_anual`, `p_mes_seco`, `pet_anual` (mm), `composicao` (e.g. `Csb 50.0% · ET 33.0% · Dsc 14.5% · ...`) |
| `comunas_thornthwaite.csv` | `tipo` (e.g. `C1s2A'a'`), `umidade_id`, `subtipo_id`, `termica_id`, `concentracao_id`, `Im`, `Ih`, `Ia` (%), `ETP_anual`, `DEF_anual`, `EXC_anual` (mm), `composicao_umidade` |
| `comunas_holdridge.csv` | `zona_id` (1–38), `biotemperatura` (°C), `P_anual`, `ETP_anual` (mm; Holdridge PET), `razao_ETP`, `composicao` (zone code and %) |

`composicao_comunas.json` — `{ "<id>": { "<layer>": [[code, %], ...] } }`, layers `koppen`, `th_umidade`,
`th_subtipo`, `th_termica`, `th_concentracao` and `holdridge`; classes with ≥ 0.5% of the area.

`mensal_comunas.json` — `{ "<id>": { "tas": [12 values, °C], "pr": [12, mm], "pet": [12, mm] } }`.

<p align="center"><img src="assets/divisor.svg" width="100%" height="12" alt=""></p>

## 🔬 Methodology

Same as [ClimaTec AR](https://github.com/fcoliveira-utfpr/climate_argentina) and
[ClimaTec PY](https://github.com/fcoliveira-utfpr/climate_paraguay):

1. **Data.** Monthly CHELSA V2.1 (`tas`, `pr`, `pet`) from 1991 to 2020, read as windows of the remote Cloud
   Optimized GeoTIFFs for continental Chile with a ~0.5° margin (76.2°–65.9° W, 57.0°–17.0° S).
   PET (Penman-Monteith) does not exist in the source from May/2019 to December/2020: its normal uses 28–29 years.
2. **1991–2020 normal.** Monthly mean per pixel (~1 km).
3. **Classifications**, using the vectorized functions of `agrometeorologiapy`:
   - **Köppen-Geiger** — Alvares et al. (2013), with the f/s/w seasonality of Kottek et al. (2006);
   - **Thornthwaite** — Thornthwaite (1948), Thornthwaite and Mather (1955) water balance, AWC = 100 mm,
     CHELSA Penman-Monteith PET, tables from Aparecido et al. (2016);
   - **Holdridge** — 38 zones from Jungkunst et al. (2021), Holdridge PET = 58.93 × biotemperature.
4. **Maps.** 3×3 mode filter to remove isolated pixels and clipping by the country boundary. Areas and
   commune statistics use the **unfiltered** classification.
5. **Communes.** Majority class by area (pixels weighted by cos(latitude)), composition and means of the variables.
   GADM 4.1 boundaries clipped to continental Chile (the communes of Isla de Pascua and Juan Fernández drop out).
   Fixes to GADM 4.1: region names truncated at 32 characters or in English (O'Higgins, Aysén, Metropolitana de
   Santiago) were restored, and the commune of **Pozo Almonte** (Tamarugal), which GADM labels "Tocopilla", was renamed.
   GADM draws the commune of **Iquique** as a tiny polygon (3 pixels): its statistics are not representative.

<p align="center"><img src="assets/divisor.svg" width="100%" height="12" alt=""></p>

## ✅ Validation and uncertainty

| Check | Result |
|---|---|
| Monthly temperature vs. 14 GHCN-Daily stations (1991–2020, same months) | mean bias +0.07 °C, MAE 0.96 °C, r = 0.98 |
| Annual precipitation vs. 11 synoptic stations (NOAA GSOD¹) | median relative bias +36.5%; 2 stations within ±10%; monthly r = 0.94 |
| Köppen-Geiger vs. Beck et al. (2023), V2, 1991–2020, 1 km | 77.2% of the area (89.9% for the main groups) |
| Same classifications with TerraClimate 1991–2020 | Köppen 65.4% · Thornthwaite moisture 70.2% · Holdridge 45.0% |
| Same classifications with CR2MET v2.5 1991–2020 (0.05°)² | Köppen 72.0% (87.2% for the groups) · Thornthwaite moisture 77.1% · Holdridge 54.2% |
| Annual precipitation, CR2MET vs. CHELSA | CR2MET = 71% of the CHELSA volume (North 57%, Centre 91%, South 63%); mean temperature (CR2MET − CHELSA): −0.96 / +0.55 / +0.59 °C |
| Interannual stability (share of years in the normal's class) | Köppen 73% · Thornthwaite 78% · Holdridge 73% |
| Sensitivity (% of the area that changes class) | T ±0.5 °C: Köppen 8–9%, Holdridge 15–16%; P ±10%: 3% / 13–16% / 7–8%; AWC 50–150 mm: ≈ 2%; PET method: Thornthwaite 38%, Holdridge 46% |

¹ GSOD precipitation: only days with a complete total, or without report and without rain/snow occurrence (= 0 mm),
and months with ≥ 27 valid days. **GSOD totals for Chile are clearly incomplete** at several stations (e.g. Quinta
Normal, Santiago: 202 mm/year in GSOD against an official normal of about 300 mm), so this comparison overstates the
bias of CHELSA. Even so, CHELSA V2.1 is **too wet in central and northern Chile** (Santiago ≈ 500 mm; tens of mm in
the coastal Atacama, where the observed normal is a few mm) and much wetter than TerraClimate in the southern Andes
(mean difference ≈ 900 mm/year). In the south (Valdivia, Punta Arenas) it agrees with the stations within 3%.
The Köppen-Geiger classes are robust to this bias (P −10%: 3% of the area changes class); the Thornthwaite moisture
classes of central Chile are the most affected.

² **CR2MET v2.5** (Boisier, 2023) is the reference gridded product for Chile (daily precipitation and temperature,
0.05°, calibrated with DMC and DGA stations, so it is not independent from the station comparison). Its 1991–2020
normals were sampled at each ~1 km CHELSA pixel. CHELSA has more precipitation volume than CR2MET in all 16 regions: the difference
is small from Valparaíso to Los Lagos (CR2MET 76–95% of CHELSA) and large in the Norte Grande and Norte Chico
(48–69%) and in Aysén and Magallanes (55–71%). At the same 11 GSOD stations the median bias of CR2MET is +16%
(CHELSA +36%), which confirms that part of the GSOD gap comes from incomplete station totals. Replacing only the
precipitation by CR2MET changes the Köppen-Geiger class of 10.5% of the area; replacing only the temperature changes
19.8% (the 5 km grid smooths the Andean relief), so most of the Köppen disagreement between the two datasets
comes from temperature in the Andes, not from the precipitation bias. Agreement with Beck et al. (2023) is 72.6% for the
Köppen map computed with CR2MET and 77.2% for CHELSA.

<p align="center"><img src="assets/divisor.svg" width="100%" height="12" alt=""></p>

## 🔁 Reproducing the processing

```bash
python -m venv .venv && .venv/Scripts/activate          # (Linux/macOS: source .venv/bin/activate)
pip install rasterio numpy scipy pandas geopandas pyogrio matplotlib pillow requests tqdm netCDF4 "agrometeorologiapy>=0.3.0"
cd processamento
python executar_tudo.py          # ~1.5 h; downloads ~3 GB of CHELSA clips and ~1 GB of external data to ../dados_brutos/
```

`p00_externos.py` downloads the boundaries and the validation data (GADM 4.1, GHCN-Daily, NOAA GSOD, Beck et al. 2023,
TerraClimate, RESOLVE 2017, CR2MET v2.5) from their original sources. To skip the CHELSA download, unzip the assets of the
[Release](https://github.com/fcoliveira-utfpr/climate_chile/releases) into `dados_brutos/` and resume the chain from
any step (e.g. `python executar_tudo.py p04`).

<p align="center"><img src="assets/divisor.svg" width="100%" height="12" alt=""></p>

## 🌍 Languages

Interface, class names and Atlas in **Spanish** (default), **Portuguese** and **English**, chosen with the
ES · PT · EN buttons or in the URL: `?lang=es`, `?lang=pt`, `?lang=en`.

<p align="center"><img src="assets/divisor.svg" width="100%" height="12" alt=""></p>

## 💻 Local use

The pages read the data with `fetch`, so they require a server:

```bash
git clone https://github.com/fcoliveira-utfpr/climate_chile.git
cd climate_chile
python3 -m http.server 8000      # open http://localhost:8000
```

```python
import pandas as pd
url = "https://fcoliveira-utfpr.github.io/climate_chile/dados/comunas_koppen.csv"
koppen = pd.read_csv(url)
print(koppen["koppen"].value_counts())
```

<p align="center"><img src="assets/divisor.svg" width="100%" height="12" alt=""></p>

## 📚 Data sources and references

**Data**

- **CHELSA V2.1** — Karger, D. N. et al. (2017). *Scientific Data*, 4, 170122. <https://chelsa-climate.org/>
- **GADM 4.1** — administrative boundaries of Chile. <https://gadm.org/>
- **GHCN-Daily** — Menne, M. J. et al. (2012). *J. Atmos. Oceanic Technol.*, 29, 897–910.
- **NOAA GSOD** — Global Surface Summary of the Day, NOAA NCEI.
- **TerraClimate** — Abatzoglou, J. T. et al. (2018). *Scientific Data*, 5, 170191.
- **CR2MET v2.5** — Boisier, J. P. (2023). *CR2MET: A high-resolution precipitation and temperature dataset for the
  period 1960–2021 in continental Chile* (v2.5) [Data set]. Zenodo. <https://doi.org/10.5281/zenodo.7529682>
- **Köppen-Geiger 1 km** — Beck, H. E. et al. (2023). *Scientific Data*, 10, 724.
- **Ecoregions 2017** — Dinerstein, E. et al. (2017). *BioScience*, 67, 534–545.

**Methods**

- Alvares, C. A. et al. (2013). *Meteorologische Zeitschrift*, 22(6), 711–728.
- Aparecido, L. E. O. et al. (2016). *Ciência e Agrotecnologia*, 40(4), 405–417.
- Holdridge, L. R. (1967). *Life zone ecology*. Tropical Science Center, San José, Costa Rica.
- Jungkunst, H. F. et al. (2021). *Journal of Plant Nutrition and Soil Science*, 184, 5–11.
- Kottek, M. et al. (2006). *Meteorologische Zeitschrift*, 15(3), 259–263.
- Thornthwaite, C. W. (1948). *Geographical Review*, 38(1), 55–94.
- Thornthwaite, C. W.; Mather, J. R. (1955). *The water balance*. Publications in Climatology, 8(1).

<p align="center"><img src="assets/divisor.svg" width="100%" height="12" alt=""></p>

## 👤 Authorship

**Fabrício Correia de Oliveira** — Federal University of Technology – Paraná (UTFPR), Santa Helena Campus ·
fcoliveira@utfpr.edu.br

Related projects: [climate_argentina](https://github.com/fcoliveira-utfpr/climate_argentina) ·
[climate_paraguay](https://github.com/fcoliveira-utfpr/climate_paraguay) ·
[climas_brasil](https://github.com/fcoliveira-utfpr/climas_brasil) ·
[agrometeorologiapy](https://github.com/fcoliveira-utfpr/agrometeorologiapy)

<p align="center"><img src="assets/divisor.svg" width="100%" height="12" alt=""></p>
<p align="center"><b>🇨🇱 🤝 🇧🇷 UTFPR Santa Helena Campus</b></p>
