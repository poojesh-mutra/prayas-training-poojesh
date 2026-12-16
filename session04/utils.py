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
