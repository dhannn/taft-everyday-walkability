# Taft Everyday Walkability

How walkable is Taft Avenue, really? I surveyed the Vito Cruz–Quirino stretch on foot, classed every sidewalk segment and obstruction on both sides, and turned it into a set of maps.

![Sidewalk width and obstruction overlay along the Vito Cruz–Quirino corridor](final_maps/map_width_obs_overlay.png)

## What I found

- **About 1.8 km of sidewalk surveyed**, split into 93 subsegments across 9 segments, both sides of the road.
- **Almost a quarter of it is below the accessibility minimum.** About 23% of the surveyed length (18 subsegments) is W2 or narrower: tight for two people, single file, or no sidewalk at all. Some of these stretches force pedestrians into traffic.
- **The sidewalk is fragmented.** About 58% is W4 or wider (room for three people or more), but narrow stretches sit between the wide ones, so the corridor doesn't hold a consistent width.
- **Obstructions are mostly utilities.** I logged 209 obstruction points (351 objects, since many points are clusters, like a row of poles). About two thirds of the points are utilities: electricity poles, road signs, fixtures. The rest are trees and planters (56) and permanent structures such as LRT columns (14).
- **Most obstructions take away about one person's width** (123 of 209 are reduction class W1). On a sidewalk that's already narrow, that matters.

## The maps

| Sidewalk width | Obstructions | Adjacent property |
|---|---|---|
| ![Sidewalk width](final_maps/map_sidewalk_width.png) | ![Obstructions](final_maps/map_static_obstructions.png) | ![Adjacent property](final_maps/map_adjacent_property.png) |

SVG versions are in `final_maps/`, and the full presentation is in `slides.pdf`.

## How I measured

**Sidewalk width** is classed by how many people can walk side by side:

| Class | Width | Capacity |
|---|---|---|
| W0 | none | no sidewalk |
| W1 | < 0.8 m | one person |
| W2 | 0.8–1.3 m | two people, constrained |
| W3 | 1.3–2 m | two people comfortably |
| W4 | 2–3 m | three people |
| W5 | > 3 m | plaza-like |

W2 and below fall under the accessibility minimum (the dashed line on the maps).

**Obstructions** are typed as utilities (UTL), vegetation (VGT) or permanent structures (STR), and classed by how much width they take away, on the same W scale. Each one has a confidence rating from the field.

## The pipeline

```
data/0_field/          raw field survey (GeoPackage)
  → notebooks/00_data_cleaning.ipynb    snap points and lines onto the survey segments, assign IDs, pull OSM context
data/1_cleaned/        cleaned layers + OpenStreetMap buildings, roads, railways
  → notebooks/01_data_maps.ipynb        thematic maps
  → notebooks/02_presentation_maps.ipynb   segment-by-segment stills for the presentation
data/2_data_layers/    map layers (SVG)
data/3_presentation_layers/   presentation stills (SVG)
final_maps/            finished maps (PNG, SVG, Illustrator)
```

Everything is in EPSG:32651 (WGS 84 / UTM zone 51N), so distances and widths are in metres. Field points are snapped onto the survey lines with shapely (`scripts/snap.py`), and the basemap comes from OpenStreetMap via osmnx (`scripts/query_osm.py`).

## Running it

```bash
git clone https://github.com/dhannn/taft-everyday-walkability.git
cd taft-everyday-walkability
pip install -r requirements.txt
jupyter lab
```

Then run the notebooks in order (00 → 01 → 02).

## Credits

Sidewalk and obstruction data: my own fieldwork, 2026. Basemap: © OpenStreetMap contributors (ODbL). Made for DAT401M at De La Salle University.

*This README was revised with help from Claude (Anthropic). The findings were computed from the cleaned data in this repo, and I reviewed them. The fieldwork, data processing, notebooks and maps are my own work.*
