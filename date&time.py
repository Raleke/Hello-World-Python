import datetime

date = datetime.date(2025, 2,10)
today = datetime.date.today()


time = datetime.time(10,25, 32)


now = datetime.datetime.now()
now = now.strftime("%H:%M:%S  %m/%d/%Y")

target_datetime = datetime.datetime(2020, 2, 20, 12, 45, 32)
current_datetime = datetime.datetime.now()

if target_datetime <current_datetime:
    print("Target date has passed")
else:
    print("Target date has not passed")
print(now)
print(time)
print(date)
print(today)