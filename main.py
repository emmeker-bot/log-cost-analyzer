import sys
from pathlib import Path

from parsers import parse_logs, parse_billing
from report import summarize_logs, summarize_billing, busiest_minute, display_and_save


def main():
    if len(sys.argv) != 3:
        print("Usage: python main.py app.log billing.csv", file=sys.stderr)
        return 1
    log_path, billing_path = map(Path, sys.argv[1:])
    try:
        events, malformed = parse_logs(log_path)
        billing = parse_billing(billing_path)
        minute, count = busiest_minute(events)
        display_and_save(summarize_logs(events), summarize_billing(billing),
                         malformed, minute, count, Path.cwd())
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
