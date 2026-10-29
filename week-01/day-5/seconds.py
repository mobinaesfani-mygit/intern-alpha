# TASK 01.5.B / this program take a seconds then return day, hour,minute,second

seconds = int(input("seconds: "))

day = seconds // 86400
rest_day = seconds % 86400 

hour = rest_day // 3600 
rest_hour = rest_day % 3600 

minute = rest_hour // 60
second = rest_hour % 60


print(f"{seconds} seconds = {day} days {hour:02d}:{minute:02d}:{second:02d}")