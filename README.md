# Trade Analysis - Assignment Package

This repository contains a reproducible pipeline for migrating Excel-based international trade analysis into a Python + SQL workflow and producing assets for PowerBI / Tableau.

## Contents
- `src/` - Python modules for ingestion, parsing, standardization, feature engineering, and DB load.
- `sql/` - Database schema and example queries (YoY, Pareto, supplier longevity, micro-level queries).
- `notebooks/` - Starter notebook for EDA (placeholder).
- `data/raw/` - Place your raw Excel files here.
- `docs/` - Documentation and notes.

## Sample input referenced in this conversation (local path):
`/mnt/data/Screenshot 2025-11-24 002256.png`

> **Note:** The assignment referenced an Excel input. If your raw data is an image (screenshots), you'll need OCR (Tesseract or similar). This package assumes Excel input saved at `data/raw/SampleData.xlsx`.

## How to run
1. Create a Python environment and install requirements:
```bash
python -m pip install -r requirements.txt
```
2. Put your Excel file at `data/raw/SampleData.xlsx` (or adjust path in `src/ingest.py`).
3. Run the pipeline:
```bash
python src/ingest.py
```
This will produce a processed CSV at `data/processed/processed_shipments.csv`.

## Deliverables produced by this package
- `src/` scripts (parsing + feature engineering)
- `sql/` queries and schema
- `tests/` basic unit tests for the parser
- `docs/` with pipeline notes

