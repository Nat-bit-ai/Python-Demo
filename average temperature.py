days = int(input("How many day's temperature? : "))
list1 = []
for i in range(1,days+1):
    list1.append(float(input(f"Enter Day {i}'s Temperature? :")))
ave_temp = sum(list1) / days
print(f"The Average temperature of days is {ave_temp}.")
count = 0
for i in list1:
    if i > ave_temp:
        count += 1
print(f"{count} Days above average temperature.")
