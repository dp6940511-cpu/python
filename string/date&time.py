import datetime as dt
d=dt.datetime.now()

#various formats.
current_date=d.date()
print('data=',current_date)

current_time=d.time()
print('current_time=',current_time)



# d = dt.datetime.now()
# print("current date time=",d)

# date = d.strftime("%d/%m/%Y")
# print('Date String:', date)

# time = d.strftime("%H:%M:%S")
# print('Time String:', time)

# year = d.strftime("%Y")
# print('Year String:', year)

# month = d.strftime("%m")
# print('Month String:', month)

# day = d.strftime("%d")
# print('Day String:', day)



# x_time = dt.datetime.now()
# print('Current Time:', x_time)
# print("Time in 24 hours format:", x_time.strftime("%H-%M-%S"))
# print("Time in 12 hours format:", x_time.strftime("%I-%M-%S"))