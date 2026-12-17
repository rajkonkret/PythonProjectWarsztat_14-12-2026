from daty import Dates

date = Dates("17-12-2026")
date_format_db = "17/12/2026"

date_with_dash = Dates.to_dash_date(date_format_db)
d1 = date.get_date()
d2 = date_with_dash

if d1 == d2:
    print("Takie same daty")
    print(f"{d1} = {d2}")
else:
    print("Różne daty")
    print(f"{d1} != {d2}")
# C:\Users\CSComarch\PycharmProjects\PythonProjectWarsztat_14-12-2026\.venv\Scripts
# \python.exe C:\Users\CSComarch\PycharmProjects\PythonProjectWarsztat_14-12-2026
# \day4\main.py
# Takie same daty
# 17-12-2026 = 17-12-2026
