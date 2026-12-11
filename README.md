# Advanced Log & Cost Analyzer

A modular Python command-line tool that combines application log analysis with team-level billing insights. It counts service errors and warnings, skips malformed log entries, identifies over-budget teams, and exports results in JSON and CSV formats.

# Features

Parses structured log entries from `app.log`.
Counts `ERROR` and `WARNING` events by service.
Skips malformed log lines and reports their count.
Aggregates cost and budget by team using decimal arithmetic.
Flags teams whose total cost exceeds their total budget.
Identifies the busiest minute in the log (earliest minute wins a tie).
Prints formatted terminal tables using `tabulate`.
Writes `report.json` and `report.csv`.
Prints clear errors and exits with status 1 for missing input files.

# Tech stack

Python 3.10+, `tabulate`, and Python standard-library modules (`csv`, `datetime`, `decimal`, `json`, `collections`, `sys`, `pathlib`).

# Project structure
```text
log-cost-analyzer/
├── main.py            # Command-line entry point
├── parsers.py         # Log and billing parsers
├── report.py          # Aggregation, tables, and exports
├── app.log            # Sample application events
├── billing.csv        # Sample monthly costs and budgets
├── requirements.txt   # Python dependencies
├── report.json        # Generated structured report
├── report.csv         # Generated combined CSV report
├── README.md
├── .gitignore
└── .venv/             # Local only; excluded from Git
```
# Setup
Clone and enter the repository:
```bash
   git clone https://github.com/YOUR-USERNAME/advanced-log-cost-analyzer.git
   cd advanced-log-cost-analyzer
   ```
Create a virtual environment:
```bash
   python -m venv .venv
   ```
Activate it:

Windows PowerShell: `.venv\Scripts\Activate.ps1`
Windows Command Prompt: `.venv\Scripts\activate.bat`
macOS/Linux: `source .venv/bin/activate`

# Install dependencies:
```bash
   python -m pip install -r requirements.txt
   ```
Run
```bash
python main.py app.log billing.csv
```
On systems where `python` is unavailable, use `python3` after activating the environment.
Both file paths are required positional arguments. Reports are written to the current working directory.
Expected results with sample data
Service log summary
Service	ERROR	WARNING
web	2	5
db	2	3
auth	1	2
payments	1	1
Team billing summary
Team	Total cost	Total budget	Over budget?
platform	1646.15	2050.00	No
data	1700.80	1500.00	Yes
analytics	665.10	1000.00	No
payments	1961.05	1950.00	Yes
Malformed log lines skipped: 2
Busiest minute: `2026-11-20 09:01` (2 events; tied minutes are resolved by earliest timestamp)

# Output files
`report.json` contains service counts, team totals, malformed-line count, and busiest-minute details.
`report.csv` combines service and team summaries. The `section` column distinguishes the two record types; fields not relevant to a section are blank.

# How it works
`parsers.py` validates log timestamps and levels, retains full messages, and reads billing CSV values as `Decimal`.
`report.py` aggregates service and team metrics, finds the busiest minute, formats terminal tables, and writes exports.
`main.py` validates the command-line arguments and coordinates processing. Missing inputs or invalid billing data produce a clear error and exit status 1.
Git hygiene
The `.gitignore` excludes `.venv/`, `__pycache__/`, and `*.pyc`. Commit `requirements.txt`, not the virtual environment.

# Notes
The included log and billing records are sample data. The cost figures use the source file's units; no currency is assumed. This project is a command-line batch analyzer, not a live monitoring system.

Parses `app.log` and `billing.csv`, counts ERROR/WARNING events per service, aggregates team costs and budgets, flags over-budget teams, skips malformed log lines, and identifies the busiest minute. Exports `report.json` and `report.csv`.

## Requirements
Python 3.10 or newer.

## Setup
```bash
python -m venv .venv
```
Activate on Windows PowerShell: `.venv\Scripts\Activate.ps1`. On macOS/Linux: `source .venv/bin/activate`.

```bash
python -m pip install -r requirements.txt
python main.py app.log billing.csv
```

# How to run it
Run from the project folder. Output files are written to the current working directory. Missing input files or invalid billing data produce an error and exit status 1. The CSV combines service and team rows using a `section` column.



# Author

[Andy Olisaemeka ==> emmeker@gmail.com]
