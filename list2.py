#create  a list of 10 numbers print the sum of last 4 elements of the list find out the difference between the max and min number in the list ,insert a number in a list at 6 position this number must be one third of number stored at fourth position in the list.can apply different functions.
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
# Sum of last 4 elements   
sum_last_4 = numbers[-1] + numbers[-2] + numbers[-3] + numbers[-4]
print("sum of last 4 elements:", sum_last_4)
# Difference between max and min number
max_num = max(numbers)
min_num = min(numbers)
difference = max_num - min_num  
print("Difference between max and min number:", difference)
#insert the number at 6th position 
number_to_insert = numbers[4] // 3
numbers.insert(5, number_to_insert) 
print("List after inserting the number at 6th position:", numbers)


