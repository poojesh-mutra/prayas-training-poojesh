from readers import CsvReader, JsonReader
from roster import EmployeeRoster


def main():
    readers = [CsvReader("employees.csv"), JsonReader("employees.json")]
    roster = EmployeeRoster.from_readers(readers)

    print(f"Employee count: {len(roster)}")
    print(roster)
    print(f"Total monthly salary: {roster.total_salary:,.2f}")
    print(list(roster))


if __name__ == "__main__":
    main()