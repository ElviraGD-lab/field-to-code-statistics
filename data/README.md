# Data passport

The lessons read their data from this folder. The files here are small; larger files (fire detections, terrain models) are published with the chapter that first uses them. This file says, for every dataset, where it comes from and under which licence.

The working coordinate system of the book is **ETRS89 / UTM zone 30N (EPSG:25830)**.

## Files in this folder

| File | Size | What it is | Source | Licence and attribution |
|---|---|---|---|---|
| `ifn4_asturias_trees.csv` | 54,107 rows, 10 columns | Trees of the plots of the Fourth National Forest Inventory (IFN4) in Asturias: one row is the inventory record of one tree on one plot, stumps of trees felled after IFN3 included. Main table of the lessons from lesson 2 on | MITECO, Cuarto Inventario Forestal Nacional (IFN4), open field database of Asturias (`Ifn4p33-asturias.accdb`, [download page](https://www.miteco.gob.es/es/biodiversidad/temas/inventarios-nacionales/inventario-forestal-nacional/cuarto_inventario.html)), table `PCMayores`; made with [`code/data/make_ifn4_trees.py`](../code/data/make_ifn4_trees.py) | Reuse allowed citing the source: «Fuente: Ministerio para la Transición Ecológica y el Reto Demográfico (MITECO), Inventario Forestal Nacional (IFN4)» |
| `towers.csv` | 33 rows | Towers of the 400 kV line of the eastern corridor at Puerto de Pajares (Asturias – León, Spain) | Pajares project, 2026-10-17: OpenStreetMap topology; positions checked by hand on the PNOA orthophoto and LiDAR; heights and slopes derived from PNOA LiDAR and MDT02 | ODbL 1.0 (contains information from OpenStreetMap). © OpenStreetMap contributors. «Obra derivada de LiDAR-PNOA-cob3 2022-2025 CC-BY 4.0 scne.es». «Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es» |
| `spans.csv` | 34 rows | Spans between neighbouring towers of the same line | same | same |
| `lines.csv` | 5 rows | The five line sections of the corridor (N, A, B, C, S) | same | same |
| `sepa_112_trees_powerlines_2012_2026.csv` | 32,847 rows | Incidents handled by the 112 emergency service of Asturias, by day, municipality, locality and type (fallen tree; tree or branch on a road or vehicle; tree or branch on a power line; fallen power line or pole; loss of electricity supply), 2012-06-15 to 2026-11-19. Separator `;`, UTF-8 with BOM, dates as DD/MM/YYYY. Unchanged copy of the file received | Data request to SEPA, answered 2026-11-24 | Reuse allowed with the attribution: «Fuente: Servicio de Emergencias del Principado de Asturias (SEPA) – 112 Asturias. Extracción de 19/11/2026», without changing the meaning of the data |
| `asturias_municipalities.gpkg` | 78 polygons | Municipalities of Asturias: `name`, `ine_code` (INE municipality code), `osm_id`, `area_km2`; layer `municipalities` | OpenStreetMap, Geofabrik extract of Asturias of 2026-09-15; reprojected to EPSG:25830 | ODbL 1.0. © OpenStreetMap contributors |

## How the tree table was made

- Source: table `PCMayores` of the open IFN4 field database of Asturias, read with the script `code/data/make_ifn4_trees.py`.
- `plot_id` joins the three plot codes of the database: `Estadillo` + "-" + `Cla` + `Subclase`, for example `0446-A1`.
- The other columns are the database fields with English names: `tree_number` (`nArbol`), `ifn3_tree` (`OrdenIf3`), `ifn4_tree` (`OrdenIf4`), `species_code` (`Especie`), `diameter1_mm` (`Dn1`), `diameter2_mm` (`Dn2`), `height_m` (`Ht`), `quality` (`Calidad`), `form` (`Forma`).
- Heights are rounded to 0.1 m: the database stores them as single-precision numbers, so 7.9 would otherwise be read as 7.900000095. All other values are copied unchanged.
- The table has no plot coordinates.
- SHA-256 of the file: `89349dee247efd429335d072fb272f0fde26838b955e9c8eba486fa31d1f0f34`.
- The meaning of the codes (for example `ifn4_tree` = 0 for the stump of a tree felled after IFN3) is given in MITECO's description of the IFN4 field databases, the [documentador](https://www.miteco.gob.es/content/dam/miteco/es/biodiversidad/temas/inventarios-nacionales/ifn/ifn4/documentador_ifn4_campo_tcm30-536595.pdf), annex 39 (tree numbers), annex 12 (species), annexes 14 and 15 (quality and form).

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
| PNOA LiDAR and terrain models (MDT02; DTM 1 m derived from the 3rd coverage) | CNIG / IGN | CC BY 4.0: «LiDAR-PNOA-cob1 2012 CC-BY 4.0 scne.es», «LiDAR-PNOA-cob3 2022-2025 CC-BY 4.0 scne.es» (the attribution formula of each coverage, as CNIG gives it); «Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es» |
| Active fire detections VIIRS S-NPP, Asturias, 2012–2025 | NASA FIRMS | open data; «We acknowledge the use of data and/or imagery from NASA's Fire Information for Resource Management System (FIRMS) (https://earthdata.nasa.gov/firms), part of NASA's Earth Science Data and Information System (ESDIS).» |
| Service continuity indices TIEPI and NIEPI by zone type, Spain | MITECO | reuse allowed citing the source (MITECO legal notice) |
| National Forest Inventory IFN4, tables 920, 924 and 926 | MITECO | reuse allowed citing the source (MITECO legal notice) |
