n=[1,2,3,4]
try:
    print(n[0]/'a')
except ValueError:
    print("value error divisor is not in right form")
except IndexError:
    print("list index out of range")
except TypeError:
    print("divisor type mismatch")
except NameError:
    print("Divisor variable not defined")
else:
    print("execution success...")
finally:
    print("end..")

