import csv
import json
from collections import Counter
from decimal import Decimal
from pathlib import Path

from tabulate import tabulate


def summarize_logs(events):
    counts = {}
    for event in events:
        service = event["service"]
        counts.setdefault(service, {"service": service, "ERROR": 0, "WARNING": 0})
        if event["level"] in ("ERROR", "WARNING"):
            counts[service][event["level"]] += 1
    return sorted(counts.values(), key=lambda row: (-(row["ERROR"] + row["WARNING"]), row["service"]))


def summarize_billing(records):
    teams = {}
    for row in records:
        team = row["team"]
        teams.setdefault(team, {"team": team, "cost": Decimal("0"), "budget": Decimal("0")})
        teams[team]["cost"] += row["cost"]
        teams[team]["budget"] += row["budget"]
    return [{"team": row["team"], "cost": f'{row["cost"]:.2f}',
             "budget": f'{row["budget"]:.2f}',
             "over_budget": "Yes" if row["cost"] > row["budget"] else "No"}
            for row in teams.values()]


def busiest_minute(events):
    if not events:
        return None, 0
    counts = Counter(f'{event["date"]} {event["time"][:5]}' for event in events)
    minute, count = sorted(counts.items(), key=lambda item: (-item[1], item[0]))[0]
    return minute, count


def display_and_save(services, teams, malformed, minute, count, output_dir):
    print("Service errors and warnings")
    print(tabulate([[r["service"], r["ERROR"], r["WARNING"]] for r in services],
                   headers=["Service", "ERROR", "WARNING"], tablefmt="grid"))
    print("\nTeam costs and budgets")
    print(tabulate([[r["team"], r["cost"], r["budget"], r["over_budget"]] for r in teams],
                   headers=["Team", "Total cost", "Total budget", "Over budget?"], tablefmt="grid",
                   disable_numparse=True))
    print(f"\nMalformed log lines skipped: {malformed}")
    print(f"Busiest minute: {minute} ({count} events)" if minute else "Busiest minute: N/A")
    data = {"services": services, "teams": teams, "malformed_lines": malformed,
            "busiest_minute": {"minute": minute, "events": count}}
    (output_dir / "report.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    with (output_dir / "report.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["section", "name", "errors", "warnings", "cost", "budget", "over_budget"])
        for row in services:
            writer.writerow(["service", row["service"], row["ERROR"], row["WARNING"], "", "", ""])
        for row in teams:
            writer.writerow(["team", row["team"], "", "", row["cost"], row["budget"], row["over_budget"]])
    print("Reports saved to report.json and report.csv")
