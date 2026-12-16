import functools
import time


def timer(func):
    """Print how long a function takes."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"{func.__name__} took {end - start:.6f} seconds")
        return result

    return wrapper


def log_call(func):
    """Print a function name and its arguments before the call."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"calling {func.__name__} args={args} kwargs={kwargs}")
        return func(*args, **kwargs)

    return wrapper


@log_call
def net_pay(gross: float, tax_rate: float = 0.1, bonus: float = 0) -> float:
    """Return pay after tax, plus bonus."""
    pay = gross - (gross * tax_rate) + bonus
    return pay


def add_tag(tag: str, tags: list[str] | None = None) -> list[str]:
    """Append tag to tags and return the list (a new list when tags is None)."""
    if tags is None:
        tags = []
    tags.append(tag)
    return tags


def summarise(*amounts: float, **labels: str) -> str:
    """Return 'total=<sum> count=<n>' followed by any labels as key=value."""
    total = sum(amounts)
    result = f"total={total} count={len(amounts)}"
    for key, value in labels.items():
        result += f" {key}={value}"
    return result


class BadRecordError(ValueError):
    """A record could not be parsed."""


def parse_record(line: str) -> dict:
    """Parse 'name,team,salary' into a dict; raise BadRecordError if it is invalid."""
    parts = line.split(",")

    if len(parts) != 3:
        raise BadRecordError(f"expected 3 fields, got {len(parts)}: {line}")

    name, team, salary_text = parts

    try:
        salary = float(salary_text)
    except ValueError as err:
        raise BadRecordError(f"salary is not a number: {line}") from err

    return {"name": name, "team": team, "salary": salary}