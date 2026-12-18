class EmployeeRoster:
    """Hold a list of employees and give simple summaries."""

    def __init__(self, employees):
        self._employees = list(employees)

    @classmethod
    def from_readers(cls, readers):
        employees = []
        for reader in readers:
            employees.extend(reader.read())
        return cls(employees)

    def __len__(self):
        return len(self._employees)

    def __str__(self):
        teams = set()
        for employee in self._employees:
            teams.add(employee.team)
        return f"Roster: {len(self._employees)} employees, {len(teams)} teams"

    def __eq__(self, other):
        if not isinstance(other, EmployeeRoster):
            return NotImplemented
        return self._employees == other._employees

    def __iter__(self):
        return iter(self._employees)

    @property
    def total_salary(self):
        total = 0
        for employee in self._employees:
            total += employee.salary
        return total