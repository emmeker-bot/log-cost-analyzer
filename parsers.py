import csv
from datetime import datetime
from decimal import Decimal, InvalidOperation


def parse_logs(path):
    events = []
    malformed = 0
    with open(path, encoding="utf-8") as file:
        for line in file:
            try:
                date, time, level, service, message = line.strip().split(maxsplit=4)
                datetime.strptime(f"{date} {time}", "%Y-%m-%d %H:%M:%S")
                if level not in {"INFO", "WARNING", "ERROR"} or not message:
                    raise ValueError("invalid log entry")
                events.append({"date": date, "time": time, "level": level,
                               "service": service, "message": message})
            except ValueError:
                malformed += 1
    return events, malformed


def parse_billing(path):
    records = []
    with open(path, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            try:
                records.append({"team": row["team"], "service": row["service"],
                                "month": row["month"], "cost": Decimal(row["cost"]),
                                "budget": Decimal(row["budget"])})
            except (KeyError, InvalidOperation, TypeError) as exc:
                raise ValueError(f"Invalid billing row: {row}") from exc
    return records
