import re
text="This is is a simple simple test of of regex"
#\1 refers back to whatever group 1 matched -- a repeated word check
pattern=r"\b(\w+)\s+\1\b"
repeats=re.findall(pattern, text, flags=re.IGNORECASE)
print("Reapted words found:", repeats)

#r means raw
#\b means start or end words
