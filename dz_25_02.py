# 02 Генератор дат

from datetime import timedelta, date

def date_gen(start_date):
    current_date = date(start_date[0], start_date[1], start_date[2])
    while True:
        yield (current_date.year, current_date.month, current_date.day)
        current_date += timedelta(days=1)

g = date_gen((2023, 10, 15))
print("Начальная дата: 2023, 10, 15")
print(next(g))  # (2023, 10, 15)
print(next(g))  # (2023, 10, 16)
print(next(g))  # (2023, 10, 17)

g = date_gen((2023, 11, 29))
print("Начальная дата: 2023, 11, 29")
print(next(g))  # (2023, 11, 29)
print(next(g))  # (2023, 11, 30)
print(next(g))  # (2023, 12, 1)