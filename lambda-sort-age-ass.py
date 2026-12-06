p=[("ram",85),("sita",44),("har",22),("raj",9)]
age=sorted(p, key=lambda p1:p1[1])
print(age)
print(age[2])



p=[("ram",85),("sita",44),("har",22),("raj",9)]
age=sorted(p, key=lambda p1:p1[0])
print(age)
