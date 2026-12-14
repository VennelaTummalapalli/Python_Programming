try:
    n=int(input("Enter number: "))
    print(10/n)
except ValueError:
    print("Not a number")
except ZeroDivisionError:
    print("Cannot divide byy zero")
else:
    print("No error")
finally:
    print("always runs")
