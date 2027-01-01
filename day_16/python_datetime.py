# Day 16: Python Date Time

from datetime import datetime


# 1. Get Current Date and Time
now = datetime.now()
day, month, year, hour, minute, timestamp = now.day, now.month, now.year, now.hour, now.minute, now.timestamp()

# 2. Format Current Date and Time
current_date = now.strftime("%m/%d/%Y, %H:%M:%S")
print(current_date)

# 3. Convert Time String to Datetime
date_string = "5 December, 2019"
print(datetime.strptime(date_string, "%d %B, %Y"))

# 4. Calculate Time Difference Until New Year
new_year = datetime(year = 2027, month = 1, day = 1, hour = 0, minute = 0, second = 0)
print('Time left for new year:', new_year - now)

# 5. Calculate Time Difference From Unix Epoch
t = datetime(year = 1970, month = 1, day = 1, hour = 0, minute = 0, second = 0)
print('Time difference from January 1, 1970 and now is', now - t)

# 6. Uses of the Datetime Module
print("The datetime module can be used to schedule events, manage deadlines, track user activity, log when events occur, etc.")