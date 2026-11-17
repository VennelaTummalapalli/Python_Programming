import re
text="Order #4521 sgipped, Order #76 pending, Oder #903 done"
orders=re.findall(r"Order #\d+", text)
print(orders)
