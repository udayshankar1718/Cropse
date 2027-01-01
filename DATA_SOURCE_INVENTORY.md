# Agricultural data source inventory

Status is deliberately conservative. “Identified” means a source exists; it does not mean a dataset has been acquired or is cleared for redistribution. The machine-readable inventory is [`data_pipeline/sources.json`](data_pipeline/sources.json).

| Source | Intended use | Coverage / availability | Current status / blocker |
|---|---|---|---|
| NASA POWER Daily Point | Historical/recent gridded weather at requested coordinates | Daily point API, documented formats and time standards; date/parameter dependent | Acquired for Hyderabad and Vijayawada, full 2025 and 6 variables per point; served by dashboard API. Not a local station or plot sensor record. Respect service limits and cite product. |
| ISRIC SoilGrids | Regional modeled soil property context | Global gridded product; REST API v2 documented as beta and subject to fair-use policy | Not downloaded. Never substitute for Soil Health Card measurements. |
| PlantVillage | Research image classifier development | Public repository describes leaf-image classes; not necessarily Indian field provenance | Not downloaded. Verify image-level license and grouping/near-duplicate metadata; repository code license does not automatically license image assets. |
| data.gov.in | Indian government datasets | Dataset/resource specific | Individual API resource, API key needs, period, license and geographic fields not yet selected. |
| Agmarknet | Reported mandi prices/arrivals | Market and report-specific | No undocumented API asserted. Establish official export/API access and usage terms first. |
| FAOSTAT | Country-level crop/agriculture context | Domain/indicator-specific | No records imported. Not plot-level suitability evidence. |
| IMD | Indian weather/climate | Product, station and access dependent | No ingestion endpoint selected or data imported. Forecasts and historical observations must remain distinct. |
| ICAR / IISS / IARI / state universities | Agronomy and soil reference publications | Publication-specific | Must cite exact dated publication and pages; homepages are not recommendation evidence. Permissions vary. |
| ICAR-IISS GFR 2026 | General fertilizer nutrient targets for rice and kharif/rabi maize | 26 Andhra Pradesh and 32 Telangana districts | Acquired and transcribed to validated CSV; API uses N/P2O5/K2O kg/ha. Not plot-specific and not product dosing. |
| DES Agriculture | Crop production/area statistics | Table/year/state/district specific | No records imported. Preserve provisional/final status and reference year. |
| NRSC | Remote sensing/geospatial layers | Product-specific; registration or restrictions may apply | No product selected or downloaded. |
| World Bank | National development/agriculture indicators | Country-level, indicator-specific | Context only; no plot-level inference. Verify terms per product. |
| Copernicus CDS | Climate/reanalysis products | Product-specific, account/API access often required | No credentials available and no data imported. |

Primary official references checked for this inventory:

- [NASA POWER Daily API documentation](https://power.larc.nasa.gov/docs/services/api/temporal/daily/)
- [ISRIC REST API entry and fair-use notice](https://rest.isric.org/)
- [PlantVillage dataset repository](https://github.com/spMohanty/PlantVillage-Dataset)
- [data.gov.in](https://data.gov.in/)
- [Agmarknet](https://agmarknet.gov.in/)
- [FAOSTAT](https://www.fao.org/faostat/)
- [IMD](https://mausam.imd.gov.in/)
- [ICAR](https://icar.org.in/), [ICAR-IISS](https://iiss.res.in/), [IARI](https://www.iari.res.in/)
- [ICAR-IISS 2026 district-wise general fertilizer recommendations (official PDF)](https://iiss.res.in/downloads/2026/GFR_Rice_Wheat_maize_Sugarcane.pdf)
- [DES Agriculture](https://desagri.gov.in/), [NRSC](https://www.nrsc.gov.in/)
- [World Bank Open Data](https://data.worldbank.org/), [Copernicus Climate Data Store](https://cds.climate.copernicus.eu/)
