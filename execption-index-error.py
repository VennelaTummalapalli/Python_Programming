n=[1,2,3,4]
try:
    print(n[7])
except:
    print("list index out of range")
else:
    print("execution success...")
finally:
    print("end..")
