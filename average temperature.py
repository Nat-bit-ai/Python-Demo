from array import array

days = int(input("How many day's temperature? : "))
a = array('f' , [])
for i in range(1,days+1):
    a.append(float(input(f"Enter Day {i}'s Temperature? :")))
ave_temp = sum(a) / days
print(f"The Average temperature of days is {ave_temp}.")
count = 0
for i in a:
    if i > ave_temp:
        count += 1
print(f"{count} Days above average temperature.")
