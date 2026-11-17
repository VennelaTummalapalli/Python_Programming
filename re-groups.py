import re
m= re.search(r"(\d{3})-(\d{4})","call 555-1234")
print(m.group(1),m.group(2))

