def set_marks(m):
    if not 0<=m<=100:
        raise ValueError("Marks must be 0-100")
    return m
try:
    set_marks(120)
except (ValueError, TypeError) as e:
    print("Invalid:", e)
