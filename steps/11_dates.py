from datetime import date, timedelta

ordered = date(2026, 12, 30)
promised = ordered + timedelta(days=3)
print(promised.isoformat(), (promised - ordered).days, promised > ordered)
