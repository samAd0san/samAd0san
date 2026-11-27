"""How long I've been building software, as a short label: "~3" in the last 3 months before a full year, else the whole number."""
from datetime import date

START = (2024, 1)  # the month the count starts


def years_label(today=None):
    today = today or date.today()
    months = (today.year - START[0]) * 12 + (today.month - START[1])
    n, r = divmod(months, 12)
    return f"~{n + 1}" if r >= 9 else str(n)


if __name__ == "__main__":
    for d in (date(2026, 11, 27), date(2026, 12, 31), date(2027, 1, 1), date(2027, 9, 30), date(2027, 10, 1), date(2028, 1, 1)):
        print(d, years_label(d))
