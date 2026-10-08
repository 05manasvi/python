
#create a list of numbers and strings  accept the vaules from users separate the list from the maximum number display the names in a decending order .
from tkinter.font import names


numbers =[]
name =[] 
n = int(input("enter the number of vaules"))
for i in range(n):
    value = input("enter the value:")
    if value.isdigit():
        numbers.append(int(value))
    else:
        name.append(value)
#max and min number
if numbers:
    max_num = max(numbers)
    print("maximum number is:", max_num)
    min_num = min(numbers)
    print("minimum number is:", min_num)
#display names in descending order
if name:
    name.sort(reverse=True)
    print("names in descending order:", name)   
    for name in names:
        print(name)

    
