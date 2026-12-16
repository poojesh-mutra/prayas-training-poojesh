from utils_updated import BadRecordError, net_pay, parse_record, timer

EMPLOYEES = [
    {"name": "Asha", "team": "DE", "salary": 85000},
    {"name": "Ravi", "team": "BI", "salary": 72000},
    {"name": "Meera", "team": "DE", "salary": 91000},
    {"name": "Kiran", "team": "DS", "salary": 98000},
    {"name": "Neha", "team": "DE", "salary": 67000},
]

LINES = ["Asha,DE,85000", "Ravi,BI,abc", "Meera,DE", "Kiran,DS,98000"]


@timer
def show_top_3():
    top_3 = sorted(EMPLOYEES, key=lambda e: e["salary"], reverse=True)[:3]
    print("Top 3 earners:")
    for employee in top_3:
        print(employee["name"], employee["salary"])


def main():
    show_top_3()

    # Equivalent list comprehension: [e for e in EMPLOYEES if e["team"] == "DE"]
    de_team = list(filter(lambda e: e["team"] == "DE", EMPLOYEES))

    print("DE team:")
    for employee in de_team:
        print(employee["name"])

    upper_names = list(map(lambda e: e["name"].upper(), EMPLOYEES))
    print("Upper-case names:", upper_names)

    print(net_pay.__name__)
    print(net_pay.__doc__)
    print("Net pay:", net_pay(85000, bonus=5000))

    good = 0
    bad = 0
    for line in LINES:
        try:
            record = parse_record(line)
        except BadRecordError as error:
            bad += 1
            print(f"skip: {line} ({error})")
        else:
            good += 1
            print(record)

    print(f"{good} good, {bad} bad")


if __name__ == "__main__":
    main()