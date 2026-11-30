# Data passport

The lessons read their data from this folder. The files here are small; larger files (fire detections, terrain models) are published with the chapter that first uses them. This file says, for every dataset, where it comes from and under which licence.

The working coordinate system of the book is **ETRS89 / UTM zone 30N (EPSG:25830)**.

## Files in this folder

| File | Size | What it is | Source | Licence and attribution |
|---|---|---|---|---|
| `towers.csv` | 33 rows | Towers of the 400 kV lines of the eastern corridor at Puerto de Pajares (Asturias – León, Spain) | Pajares project, 2026-10-17: OpenStreetMap topology; positions checked by hand on the PNOA orthophoto and LiDAR; heights and slopes derived from PNOA LiDAR and MDT02 | ODbL 1.0 (contains information from OpenStreetMap). © OpenStreetMap contributors. «PNOA cedido por © Instituto Geográfico Nacional». «Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es» |
| `spans.csv` | 34 rows | Spans between neighbouring towers of the same lines | same | same |
| `lines.csv` | 5 rows | The five line sections of the corridor (N, A, B, C, S) | same | same |
| `sepa_112_trees_powerlines_2012_2026.csv` | 32,847 rows | Incidents handled by the 112 emergency service of Asturias, by day, municipality, locality and type (fallen tree; tree or branch on a road or vehicle; tree or branch on a power line; fallen power line or pole; loss of electricity supply), 2012-06-15 to 2026-11-19. Separator `;`, UTF-8 with BOM, dates as DD/MM/YYYY. Unchanged copy of the file received | Data request to SEPA, answered 2026-11-24 | Reuse allowed with the attribution: «Fuente: Servicio de Emergencias del Principado de Asturias (SEPA) – 112 Asturias. Extracción de 19/11/2026», without changing the meaning of the data |
| `asturias_municipalities.gpkg` | 78 polygons | Municipalities of Asturias: `name`, `ine_code` (INE municipality code), `osm_id`, `area_km2`; layer `municipalities` | OpenStreetMap, Geofabrik extract of Asturias of 2026-09-15; reprojected to EPSG:25830 | ODbL 1.0. © OpenStreetMap contributors |

## How to read the 112 file

- These are calls and incidents handled by 112, not verified damage.
- One incident can appear under several types, so the number of distinct incidents is between 25,908 and 35,461.
- "Falta de suministro eléctrico" counts only calls to 112; it is not a register of power outages.
- 2012 starts on 15 June; 2026 ends on 19 November.
- The locality field is filled in 71 % of the rows and is not normalised.
- Three municipality names are written differently from `asturias_municipalities.gpkg`: «Franco (El)» / «El Franco», «Regueras (Las)» / «Las Regueras», «San Martín del Rey Aurelio» / «Samartín del Rei Aurelio».

## Other sources the book uses

| Dataset | Source | Licence and attribution |
|---|---|---|
| PNOA LiDAR and terrain models (MDT02; DTM 1 m derived from the 3rd coverage) | CNIG / IGN | CC BY 4.0: «PNOA cedido por © Instituto Geográfico Nacional»; «Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es» |
| Active fire detections VIIRS S-NPP, Asturias, 2012–2025 | NASA FIRMS | open data; «We acknowledge the use of data and/or imagery from NASA's Fire Information for Resource Management System (FIRMS) (https://earthdata.nasa.gov/firms), part of NASA's Earth Science Data and Information System (ESDIS).» |
| Service continuity indices TIEPI and NIEPI by zone type, Spain | MITECO | reuse allowed citing the source (MITECO legal notice) |
| National Forest Inventory IFN4, tables 920, 924 and 926 | MITECO | reuse allowed citing the source (MITECO legal notice) |
