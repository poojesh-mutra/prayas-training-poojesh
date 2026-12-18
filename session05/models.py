from dataclasses import dataclass

@dataclass
class Employee:
    name: str
    team: str
    salary: float

    def __post_init__(self):
        if self.salary < 0:
            raise ValueError("salary cannot be negative")

    @property
    def yearly_salary(self):
        return self.salary * 12

    def __repr__(self):
        return f"Employee('{self.name}', '{self.team}', {self.salary:,.0f})"