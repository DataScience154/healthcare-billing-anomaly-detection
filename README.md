# Healthcare billing — preliminary codebase

Starter layout for carrier-claims exploration and simple anomaly screening.

## Layout

```
Preliminary_Project/
├── README.md
├── requirements.txt
├── data/
│   ├── carrier.csv
│   └── beneficiary_2025.csv
└── src/
    ├── data_exploration.py
    └── simple_anomaly_detection.py
```

## Setup

```bash
pip install -r requirements.txt
```

## Running

From this directory (the folder that contains `data/` and `src/`):

```bash
python src/data_exploration.py
python src/simple_anomaly_detection.py
```

Scripts resolve paths from their own location, so running from another working directory still finds `data/` as long as the folder structure stays intact.

## Data notes

- **carrier.csv** — pipe-delimited (`|`) carrier claims; used by both scripts.
- **beneficiary_2025.csv** — beneficiary-level file for possible future joins; not referenced in these scripts yet.
