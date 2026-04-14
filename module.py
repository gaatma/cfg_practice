#Importing a module
import datetime

#Get the current time
x = datetime.datetime.now()

print(x)


my_date = datetime.date(2022,12,31)

#We can also format it anyway we like
print(my_date.strftime("%d/%b/%Y"))

'''
%a Returns the first three characters of the weekday, e.g. Wed.
%A Returns the full name of the weekday, e.g. Wednesday
%B Returns the full name of the month, e.g. September
%w Returns the weekday as a number, from 0 to 6, with Sunday being 0
%m Returns the month as a number, from 01 to 12
%Z Returns the timezone
%Y Returns the year in four digit format
%b Returns the first three characters of the month name
%d Returns day of the month, from 1 to 31
%H Returns the hour
%M Returns the minute, from 00 to 59
%S Returns the second, from 00 to 59
'''