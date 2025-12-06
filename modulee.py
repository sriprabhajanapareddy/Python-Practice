# write a program that disply the date and time.

from datetime import datetime

now = datetime.now()

print("current date and time:", now)

# write a program to print the date after 28 days.

from datetime import date, timedelta 

today = date.today()

future_date = today + timedelta(days=28)

print("Date after 28 days", future_date)

# write a program to print the square root of a nummber.

import math

number = 16
square_root_value = number ** 0.5
print("square root of 16 is:", square_root_value)
