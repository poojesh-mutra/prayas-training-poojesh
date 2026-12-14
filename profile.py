
#Collect user profile information and calculate yearly salary.

MONTHS_PER_YEAR = 12

def annual_salary(monthly_salary):
    """
    Calculate and return the yearly salary.
    """
    return monthly_salary * MONTHS_PER_YEAR

# Collect user information
name = input("Name: ")
age = int(input("Age: "))
monthly_salary = float(input("Monthly salary: "))

# Calculate yearly salary
yearly_salary = annual_salary(monthly_salary)

# Display the formatted profile
print("-----------------------------")
print(f"Name            : {name}")
print(f"Age             : {age}")
print(f"Monthly salary  : {monthly_salary:,.2f}")
print(f"Yearly salary   : {yearly_salary:,.2f}")
