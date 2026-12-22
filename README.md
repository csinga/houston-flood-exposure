# Flood depth across building footprints

A building centroid may miss water along the edge of a large footprint. This Houston-inspired exercise computes the exact intersection between rectangular buildings and depth cells in a synthetic city block.

Building A has 25 m² of exposure in the base scenario and 75 m² in the high scenario. Building C has no depth observations.

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python exposure.py
python exposure.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](exposure.py) · [Tests](test_exposure.py)

## How it works

Use a shared local metric origin with grid row zero at the south edge. Buildings are [west, south, east, north]. The product of horizontal and vertical overlaps gives the intersected area. Compute positive-depth area, maximum observed depth and area-weighted mean depth across all known cells. Outside coverage and null depths remain unknown.

## Interpretation and limits

All scenarios are invented. The script assumes uniform water depth within a cell and axis-aligned buildings. It estimates footprint exposure only. Building elevation, water entry, damage and insurance decisions require other data.

Author · Cedric Singa
