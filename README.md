# Log & Cost Analyzer

Parses `app.log` and `billing.csv`, counts ERROR/WARNING events per service, aggregates team costs and budgets, flags over-budget teams, skips malformed log lines, and identifies the busiest minute. Exports `report.json` and `report.csv`.

## Requirements
Python 3.10 or newer.

## Setup
```bash
python -m venv .venv
```
Activate on Windows PowerShell: `.venv\\Scripts\\Activate.ps1` (use a single backslash when typing). On macOS/Linux: `source .venv/bin/activate`.

```bash
python -m pip install -r requirements.txt
python main.py app.log billing.csv
```

Run from the project folder. Output files are written to the current working directory. Missing input files or invalid billing data produce an error and exit status 1. The CSV combines service and team rows using a `section` column.
