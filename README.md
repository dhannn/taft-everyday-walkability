# Taft Everyday Walkability

A geospatial analysis project investigating pedestrian infrastructure, sidewalk accessibility, and everyday walkability conditions along Taft Avenue in Manila, Philippines.

## Overview

This project conducts a detailed field survey and spatial analysis of pedestrian accessibility and walkability on Taft Avenue, with a focus on understanding how sidewalk width and obstructions affect the pedestrian experience. The analysis combines field-collected measurements with open-source geospatial data to create a comprehensive picture of walkability challenges and opportunities.

## Motivation

Taft Avenue is a major commercial and institutional corridor in Manila, serving thousands of pedestrians daily. However, pedestrian infrastructure varies significantly along the route. This project aims to:

- **Document sidewalk conditions** - Systematically measure and classify sidewalk widths across the corridor
- **Identify obstructions** - Map physical obstacles (poles, parking, vegetation, structures) that impede pedestrian movement  
- **Inform planning** - Provide data-driven insights for urban planners and accessibility advocates
- **Promote walkability** - Highlight areas needing improvement for pedestrian infrastructure

## Study Area

**Location:** Taft Avenue, Manila, Philippines  
**Coordinates:** ~14.563°N, 120.993°E  
**Coverage:** 9 survey segments (SEG-01A through SEG-09B) along the corridor, each surveyed on both sides

## Methodology

### Data Collection
- **Field survey:** Measured sidewalk widths and documented physical obstructions using standardized classification systems
- **Location:** Hand-collected GPS coordinates and spatial references
- **Validation:** High-confidence measurements marked during field work

### Data Processing
1. **Cleaning** - Snaps field survey points to survey segment geometries
2. **Classification** - Assigns standardized IDs and categories to all features
3. **Enrichment** - Integrates OpenStreetMap data (buildings, highways, railways)
4. **Visualization** - Generates thematic maps for analysis and presentation

## Key Findings & Data

### Sidewalk Widths
- **93 subsegments** measured across the study area
- **Classification system (W1–W5):**
  - **W1:** <0.8 m (single-file only, severely constrained)
  - **W2:** 0.8–1.3 m (tight passing, 2 people with difficulty)
  - **W3:** 1.3–2 m (two people comfortably)
  - **W4:** 2–3 m (three people)
  - **W5:** >3 m (plaza-like, open space)

### Obstructions
- **209 obstructions** catalogued and mapped
- **Types:**
  - **STR** - Permanent structures (buildings, LRT columns)
  - **PKG** - Parking infrastructure (lanes, vehicles)
  - **UTL** - Utility infrastructure (poles, signage, light fixtures)
  - **VGT** - Vegetation (trees, planters)
- **Impact:** Classified by width reduction (W1–W5 scale)

## Project Structure

```
taft_everyday_walkability/
├── README.md                         # This file
├── notebooks/                        # Jupyter notebooks for analysis pipeline
│   ├── 00_data_cleaning.ipynb        # Field data processing and geometry snapping
│   ├── 01_data_maps.ipynb            # Thematic map generation
│   └── 02_presentation_maps.ipynb    # Presentation-ready SVG exports
├── scripts/                          # Python modules
│   ├── snap.py                       # Geometry snapping utilities
│   ├── query_osm.py                  # OpenStreetMap data retrieval
│   ├── styles.py                     # Visualization styling
│   └── viz.py                        # Mapping functions
├── data/                             # Data directories
│   ├── 0_field/                      # Raw field survey data (GeoPackage format)
│   ├── 1_cleaned/                    # Processed and cleaned data
│   └── 3_presentation_layers/        # Final SVG maps for presentation
└── final_maps/                       # Exported map images and design files
    ├── *.ai                          # Illustrator design files
    ├── *.png                         # Exported map images
    └── *.svg                         # Vector map exports
```

## Data Pipeline

The project follows a three-stage pipeline:

### Stage 1: Data Cleaning (`00_data_cleaning.ipynb`)
- Loads raw field survey data (sidewalk widths and obstructions GeoPackage files)
- Snaps field measurements to survey segment geometries
- Assigns standardized geographic IDs (SS-* for subsegments, OBS-* for obstructions)
- Enriches data with OpenStreetMap context (buildings, highways, railways)
- Outputs cleaned GeoPackage files to `data/1_cleaned/`

### Stage 2: Thematic Mapping (`01_data_maps.ipynb`)
- Creates publication-quality thematic maps showing distinct phenomena
- Visualizes sidewalk width distribution, obstruction patterns, and combined analyses
- Generates PNG and SVG versions for various audiences

### Stage 3: Presentation Maps (`02_presentation_maps.ipynb`)
- Produces narrative-driven maps highlighting specific segments progressively
- Creates focused views for DLSU area and other key sections
- Exports segment-by-segment "stills" for presentation deck
- Outputs to `data/3_presentation_layers/`

## Getting Started

### Prerequisites
- Python 3.7+
- Required packages (see `Dependencies` below)
- Git (for cloning the repository)

### Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd taft_everyday_walkability
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Analysis

1. **Open Jupyter Lab/Notebook:**
   ```bash
   jupyter lab
   ```

2. **Execute notebooks in order:**
   - `notebooks/00_data_cleaning.ipynb` - Processes raw data
   - `notebooks/01_data_maps.ipynb` - Generates thematic visualizations
   - `notebooks/02_presentation_maps.ipynb` - Creates presentation maps

Each notebook includes markdown documentation explaining each step.

## Dependencies

Core packages:
- **geopandas** - Geospatial dataframe operations
- **matplotlib** - Visualization and map rendering
- **shapely** - Geometric operations (snapping, buffering, etc.)
- **osmnx** - OpenStreetMap data retrieval
- **jupyter** - Interactive notebook environment
- **pandas** - Data frame operations

Install all dependencies:
```bash
pip install geopandas matplotlib shapely osmnx jupyter pandas
```

## Output Files

### Data Outputs (GeoPackage format)
- `data/1_cleaned/sidewalk_width.gpkg` - Processed sidewalk width measurements
- `data/1_cleaned/obstructions.gpkg` - Catalogued obstructions
- `data/1_cleaned/buildings.gpkg` - Building footprints from OSM
- `data/1_cleaned/highways.gpkg` - Road network from OSM
- `data/1_cleaned/railways.gpkg` - Railway infrastructure from OSM

### Map Outputs
- `final_maps/*.png` - High-resolution map images for reports
- `final_maps/*.svg` - Vector maps for presentations
- `data/3_presentation_layers/still-*.svg` - Segment-by-segment presentation maps

### Presentation
- `slides.pdf` / `slides.pptx` - Full presentation deck with findings and recommendations

## Contact & Attribution

For questions about the methodology or findings, please refer to the project documentation or contact the project team.

---

## AI Generation Disclosure

**README Note:** This README file was generated by an AI language model (Claude) based on examination of the project structure, code, and notebooks. The README content has been reviewed and validated by the project creator. 

**Scope of AI Usage:** AI assistance was used **only** for generating this README documentation. All other project work—including field data collection, survey methodology, data processing scripts, analysis notebooks, visualizations, and project findings—was conducted by the project creator.
