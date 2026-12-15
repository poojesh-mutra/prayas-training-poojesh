import random


def create_big_file(path):
    # seed makes the random numbers the same every time we run the file.
    random.seed(42)
    departments = ["DE", "BI", "QA", "DS"]

    with open(path, "w") as file:
        file.write("name,dept,salary\n")
        for number in range(1, 100001):
            dept = random.choice(departments)
            salary = random.randint(40000, 120000)
            file.write(f"Employee{number},{dept},{salary}\n")


def read_rows(path):
    with open(path) as file:
        # Skip the header line: name,dept,salary
        next(file)

        # Read one line at a time. Do not load the full file into memory.
        for line in file:
            name, dept, salary = line.strip().split(",")

            # yield gives one row, then pauses until the next row is asked for.
            yield {"name": name, "dept": dept, "salary": int(salary)}


path = "employees_big.csv"
create_big_file(path)

# Count employees in each department, one row at a time.
count_by_dept = {}
for row in read_rows(path):
    dept = row["dept"]
    count_by_dept[dept] = count_by_dept.get(dept, 0) + 1

# Generator expression: give salaries one at a time to max().
# read_rows(path) is called again because the first generator is finished.
highest_salary = max(row["salary"] for row in read_rows(path))

print("Count by department:", count_by_dept)
print("Total rows:", sum(count_by_dept.values()))
print("Highest salary:", highest_salary)