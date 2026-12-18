import csv
import json
from abc import ABC, abstractmethod

from models import Employee

class BaseReader(ABC):
    """Base class for employee file readers."""

    def __init__(self, path):
        self.path = path

    @abstractmethod
    def read(self):
        """Read employees from the file and return a list of Employee."""


class CsvReader(BaseReader):
    """Read employees from a CSV file."""

    def read(self):
        employees = []
        with open(self.path, newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                employee = Employee(
                    name=row["name"],
                    team=row["team"],
                    salary=float(row["salary"]),
                )
                employees.append(employee)
        return employees


class JsonReader(BaseReader):
    """Read employees from a JSON file."""

    def read(self):
        employees = []
        with open(self.path) as file:
            records = json.load(file)
            for record in records:
                employee = Employee(
                    name=record["name"],
                    team=record["team"],
                    salary=float(record["salary"]),
                )
                employees.append(employee)
        return employees
