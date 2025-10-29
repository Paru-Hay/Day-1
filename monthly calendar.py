import calendar
y = int(input("Enter year: "))
m = int(input("Enter month: ")) 
print(calendar.month(y, m))

# Yearly calendar with days 
y = int(input("Enter year: "))
m = int(input("Enter month: "))
d = int(input("Enter day: "))
print(calendar.month(y, m, d))