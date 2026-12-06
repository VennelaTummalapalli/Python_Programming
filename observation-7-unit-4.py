# Sum of Squares of Numbers
def sum_of_squares(numbers):
    total = 0
    try:
        for num in numbers:
            total = total + num ** 2
        return total
    except TypeError:
        return "Error: Please enter only numbers."
# Main Program
try:
    numbers = input("Enter numbers separated by spaces: ")
    numbers = numbers.split()
    numbers = [int(num) for num in numbers]
    result = sum_of_squares(numbers)
    print("Sum of Squares:", result)
except ValueError:
    print("Invalid input! Please enter numbers only.")
