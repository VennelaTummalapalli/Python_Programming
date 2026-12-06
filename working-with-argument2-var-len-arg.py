def total_marks(*marks):
    return sum(marks)
def show_info(**details):
    for k,v in details.items():
        print(k, "=", v)
print(total_marks(80,75,92))
show_info(name="Ravi",course="MCA")
