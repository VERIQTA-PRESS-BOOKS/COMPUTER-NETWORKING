import argparse
import json
import sys

from collections import Counter
from datetime import datetime

def analyze(filename):
    severities = Counter()
    devices = Counter()
    event_types = Counter()
    events = []
    invalid = 0

    with open(filename, encoding="utf-8") as source:
        for number, line in enumerate(source, 1):
            if not line.strip():
                continue

            try:
                record = json.loads(line)

                if not isinstance(record, dict):
                    raise ValueError("Expected JSON object")

                fields = (
                    "timestamp",
                    "device",
                    "severity",
                    "event",
                )

                if not all(
                    isinstance(record.get(field), str)
                    and record[field].strip()
                    for field in fields
                ):
                    raise ValueError("Missing or invalid field")

                timestamp = datetime.fromisoformat(
                    record["timestamp"].replace(
                        "Z", "+00:00"
                    )
                )

                if timestamp.utcoffset() is None:
                    raise ValueError(
                        "Timestamp must include timezone"
                    )

                severities[record["severity"]] += 1
                devices[record["device"]] += 1
                event_types[record["event"]] += 1

                events.append((timestamp, record))

            except (ValueError, TypeError) as exc:
                invalid += 1

                print(
                    f"Invalid record on line {number}: {exc}",
                    file=sys.stderr,
                )

    print(f"Valid events: {len(events)}")
    print(f"Invalid events: {invalid}")

    print("\nSeverity distribution:")

    for name, count in severities.most_common():
        print(f"  {name}: {count}")

    print("\nEvents by device:")

    for name, count in devices.most_common():
        print(f"  {name}: {count}")

    print("\nEvent types:")

    for name, count in event_types.most_common():
        print(f"  {name}: {count}")

    print("\nChronological timeline:")

    for timestamp, record in sorted(
        events, key=lambda item: item[0]
    ):
        print(
            timestamp.isoformat(),
            record["device"],
            record["severity"],
            record["event"],
        )

    return invalid

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("filename")
    args = parser.parse_args()

    try:
        invalid = analyze(args.filename)
    except OSError as exc:
        parser.exit(1, f"Cannot read log file: {exc}\n")

    sys.exit(2 if invalid else 0)
