# List: employees have an order, and we can add more employees later.
# Dict: each employee has named fields like name, dept, and salary.
employees = [
    {"name": "Asha", "dept": "DE", "salary": 85000, "skills": ["SQL", "Python"]},
    {"name": "Ravi", "dept": "DE", "salary": 95000, "skills": ["Python", "Spark"]},
    {"name": "Meera", "dept": "BI", "salary": 72000, "skills": ["SQL", "Power BI"]},
    {"name": "John", "dept": "QA", "salary": 55000, "skills": ["Testing", "Selenium"]},
    {"name": "Priya", "dept": "DS", "salary": 98000, "skills": ["Python", "Machine Learning"]},
    {"name": "Arun", "dept": "BI", "salary": 62000, "skills": ["Excel", "SQL"]},
    {"name": "Sara", "dept": "QA", "salary": 48000, "skills": ["Testing"]},
    {"name": "Vikram", "dept": "DE", "salary": 91000, "skills": ["SQL", "Airflow"]},
    {"name": "Neha", "dept": "DS", "salary": 67000, "skills": ["Python", "Statistics"]},
    {"name": "Kiran", "dept": "BI", "salary": 58000, "skills": ["Excel", "Tableau"]},
]

DEPTS = ("DE", "BI", "QA", "DS")  # Tuple: department names do not change.

# Set: each skill is kept only once, so duplicates are removed.
all_skills = {skill for employee in employees for skill in employee["skills"]}

# Dict: salary can be looked up quickly by employee name.
salary_by_name = {employee["name"]: employee["salary"] for employee in employees}

print(f"Employees: {len(employees)}")
print(f"Departments: {DEPTS}")
print(f"All skills: {sorted(all_skills)}")
print(f"Asha salary: {salary_by_name.get('Asha', 0)}")
print(f"Unknown salary: {salary_by_name.get('Unknown', 0)}")

