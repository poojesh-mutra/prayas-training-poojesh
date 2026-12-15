import copy

employees = [
    {"name": "Asha", "dept": "DE", "salary": 85000, "skills": ["SQL", "Python"]},
    {"name": "Ravi", "dept": "DE", "salary": 95000, "skills": ["Python", "Spark"]},
]

# team_ref is not a copy. It is another name for the same list.
team_ref = employees

# team_shallow is a new list, but the employee dicts inside are shared.
team_shallow = employees.copy()

# team_deep is a full copy. The list and the employee dicts are copied.
team_deep = copy.deepcopy(employees)

# Change the salary of the first employee.
employees[0]["salary"] = 90000

# team_ref sees 90000 because it is the same list as employees.
# team_shallow also sees 90000 because its first dict is shared.
# team_deep still sees 85000 because its dict was copied.
print("Reference:", team_ref[0])
print("Shallow copy:", team_shallow[0])
print("Deep copy:", team_deep[0])

# Add one new employee to employees.
employees.append(
    {"name": "Meera", "dept": "BI", "salary": 72000, "skills": ["SQL", "Power BI"]}
)

# employees and team_ref now have length 3 because they are the same list.
# team_shallow and team_deep still have length 2 because they are separate lists.
# This is why the shallow copy sees the salary change, but not the new employee.
print("Length employees:", len(employees))
print("Length reference:", len(team_ref))
print("Length shallow copy:", len(team_shallow))
print("Length deep copy:", len(team_deep))

# Bonus: a list cannot be a dict key because a list can change.
try:
    bad_key = {["DE", "BI"]: "departments"}
except TypeError as error:
    print("List key error:", error)

# A tuple can be a dict key because a tuple does not change.
good_key = {("DE", "BI"): "departments"}
print("Tuple key works:", good_key[("DE", "BI")])