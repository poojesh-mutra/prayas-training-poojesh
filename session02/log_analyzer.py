
LOGS = """2026-12-01 ERROR db timeout
2026-12-01 WARN disk 85% full
2026-12-02 INFO job started
2026-12-02 error api returned 500
2026-12-03 WARN retry scheduled
2026-12-03 INFO job finished
2026-12-04 DEBUG cache hit
2026-12-04 ERROR db timeout"""

error_count = 0
warn_count = 0
info_count = 0
other_count = 0

error_lines = []

first_three = []

total = 0

for line_number, line in enumerate(LOGS.splitlines(), start=1):

    if not line.strip():
        continue

    total += 1

    parts = line.split()

    date = parts[0]
    level = parts[1].upper()

    if len(first_three) < 3:
        first_three.append((date, level))

    if level == "ERROR":
        error_count += 1
        error_lines.append(line_number)

    elif level == "WARN":
        warn_count += 1

    elif level == "INFO":
        info_count += 1

    else:
        other_count += 1

else:
    print("Liftoff!")

# Print ERROR line numbers
print("ERROR lines:", ", ".join(map(str, error_lines)))

# Summary
levels = ["ERROR", "WARN", "INFO", "OTHER"]

counts = [
    error_count,
    warn_count,
    info_count,
    other_count
]

print(f"{'LEVEL':<10} | {'COUNT':<5} | SHARE")

for level, count in zip(levels, counts):
    share = (count / total) * 100
    print(f"{level:<10} | {count:<5} | {share:5.1f}%")

# First three non-blank lines
for date, level in first_three:
    print(date, level)
