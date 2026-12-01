
from collections import Counter
from pathlib import Path

LOG_FILE = Path(__file__).parent.parent / "logs" / "app.log"


def analyze_logs():
    if not LOG_FILE.exists():
        print("Log file not found!")
        return

    log_levels = Counter()
    errors = Counter()
    total_lines = 0

    with open(LOG_FILE, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            total_lines += 1
            parts = line.split(" ", 3)

            if len(parts) < 4:
                continue

            level = parts[2]
            message = parts[3]

            log_levels[level] += 1

            if level == "ERROR":
                errors[message] += 1

    print("\n===== LOG ANALYSIS =====")
    print(f"Total log entries: {total_lines}")

    print("\nLog Levels:")
    for level, count in log_levels.items():
        print(f"{level}: {count}")

    print("\nMost Common Error:")
    if errors:
        print(errors.most_common(1)[0][0])
    else:
        print("No errors found.")


if __name__ == "__main__":
    analyze_logs()
