
def calculateYearlySalary(monthlySalary):
    return monthlySalary * 12


name = input("Name: ")
age = int(input("Age: "))
monthlySalary = float(input("Monthly salary: "))

yearlySalary = calculateYearlySalary(monthlySalary)

print("-----------------------------")
print(f"Name            : {name}")
print(f"Age             : {age}")
print(f"Monthly salary  : {monthlySalary:,.2f}")
print(f"Yearly salary   : {yearlySalary:,.2f}")

