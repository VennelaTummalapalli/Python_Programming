def fact(n):
    if n==0 or n==1:
        return 1
    else:
        f=n*fact(n-1)
    return f
print(fact(1))
