"""Civil (Gregorian) dates of Kislev 5399 (Reingold-Dershowitz Hebrew calendar)."""
import datetime

EPOCH = -1373427  # R.D. of 1 Tishri AM 1


def leap(y):
    return (7 * y + 1) % 19 < 7


def months_elapsed(y):
    return (235 * y - 234) // 19


def elapsed_days(y):
    m = months_elapsed(y)
    parts = 12084 + 13753 * m
    day = 29 * m + parts // 25920
    if (3 * (day + 1)) % 7 < 3:
        day += 1
    return day


def year_delay(y):
    ny0, ny1, ny2 = elapsed_days(y - 1), elapsed_days(y), elapsed_days(y + 1)
    if ny2 - ny1 == 356:
        return 2
    if ny1 - ny0 == 382:
        return 1
    return 0


def new_year(y):
    return EPOCH + elapsed_days(y) + year_delay(y)


def days_in_year(y):
    return new_year(y + 1) - new_year(y)


def rd_to_greg(rd):
    return datetime.date.fromordinal(rd)


y = 5399
ny = new_year(y)
n = days_in_year(y)
hesh = 30 if n % 10 == 5 else 29
kis = 29 if n % 10 == 3 else 30
k1 = ny + 30 + hesh  # Tishri 30 days
print("year length", n, "Heshvan", hesh, "Kislev", kis)
print("1 Tishri", rd_to_greg(ny), rd_to_greg(ny).strftime("%A"))
print("1 Kislev", rd_to_greg(k1))
print("last Kislev", rd_to_greg(k1 + kis - 1))
