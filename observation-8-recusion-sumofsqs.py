# Function to find sum of squares
def sum_squares(numbers):
    total = 0
    for num in numbers:
        total = total + (num * num)
    return total
list1 = [2, 3, 4, 5]
print("Sum of squares:", sum_squares(list1))
