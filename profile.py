
"""
Collect user profile information and calculate yearly salary.
"""
MONTHS_PER_YEAR = 12

def calculate_yearly_salary(monthly_salary):
    """
    Calculate and return the yearly salary.
    """
    return monthly_salary * MONTHS_PER_YEAR


name = input("Name: ")
age = int(input("Age: "))
monthly_salary = float(input("Monthly salary: "))

yearly_salary = calculate_yearly_salary(monthly_salary)

print("-----------------------------")
print(f"Name            : {name}")
print(f"Age             : {age}")
print(f"Monthly salary  : {monthly_salary:,.2f}")
print(f"Yearly salary   : {yearly_salary:,.2f}")

