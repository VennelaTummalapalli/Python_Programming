def calc_bill(price, qty=1,discount=0):
    total=price*qty
    return total-total*discount/100
print(calc_bill(250,3))
print(calc_bill(250,3,10))
print(calc_bill(qty=2,price=100))
