# Dataset status

Status updated after acquisition: **NASA POWER daily weather data has been downloaded for two reference points and is used by the dashboard.** Other templates remain empty. Record counts below are exact processed record counts; they are not farmer-specific observations.

| Dataset/domain | Raw records | Validated records | DB records | Coverage/period | Status |
|---|---:|---:|---:|---|---|
| Soil card laboratory observations | 0 | 0 | 0 | None | Access/source-specific acquisition required |
| Soil modeled/reference values | 0 | 0 | 0 | None | SoilGrids identified, not downloaded; reference thresholds need separate citations |
| Disease images/labels | 0 | 0 | 0 | None | License and field-domain validation required |
| ICAR-IISS / TNAU fertilizer recommendations | 59 | 59 | 0 in registry | AP 26 districts; Telangana 32; Tamil Nadu statewide reference; rice, maize, sugarcane | Acquired/transcribed; authenticated fertilizer APIs use nutrient targets with warnings |
| NASA POWER weather | 4,380 | 4,380 | 0 in dataset registry | 2025 full year; Hyderabad and Vijayawada points | Acquired, structurally checked, served from local CSV by authenticated weather API and dashboard |
| IMD weather | 0 | 0 | 0 | None | Official access/product selection unresolved |
| Market prices/arrivals | 0 | 0 | 0 | None | Agmarknet supported access method not established |
| Synthetic records | 0 | 0 | 0 | None | No synthetic records created |

The registry count is zero because validated bundles are served directly from local CSVs and have not also been duplicated into registry records. Current crop/disease JSON files are application reference snippets, not source-verified datasets. NASA values are gridded products, not station/plot observations. Fertilizer figures are general district guidance, not plot measurements or an application schedule.
