def sum_of_squares(numbers):
    try:
        total = 0
        for num in numbers:
            if not isinstance(num, (int, float)):
                raise ValueError("List must contain only numbers")
            total += num ** 2
        return total
    except TypeError:
        return "Invalid input! Please enter a list."
# Example
numbers = [1, 2, 3, 4]
print("Sum of squares:", sum_of_squares(numbers))
