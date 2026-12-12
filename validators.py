from datetime import datetime


def validate_text(value, field):
    value = value.strip()

    if not value:
        raise ValueError(f"{field} cannot be empty.")

    return value


def validate_amount(value, field):
    try:
        amount = float(value)
    except (ValueError, TypeError):
        raise ValueError(f"{field} must be a valid number.")

    if amount < 0:
        raise ValueError(f"{field} cannot be negative.")

    return round(amount, 2)


def validate_date(value, field="Date"):
    try:
        parsed = datetime.strptime(value, "%Y-%m-%d")
        return parsed.strftime("%Y-%m-%d")
    except ValueError:
        raise ValueError(
            f"{field} must use YYYY-MM-DD format."
        )


def validate_interval(value):
    try:
        days = int(value)
    except (ValueError, TypeError):
        raise ValueError("Maintenance interval must be an integer.")

    if days < 1:
        raise ValueError("Maintenance interval must be at least 1 day.")

    return days


def validate_condition(value):
    allowed = [
        "Good",
        "Needs Repair",
        "Under Maintenance",
        "Retired"
    ]

    value = value.strip().title()

    if value not in allowed:
        raise ValueError(
            "Condition must be Good, Needs Repair, "
            "Under Maintenance, or Retired."
        )

    return value
