from stats import average, highest, lowest
...
print("Lowest :", lowest(MARKS))def lowest(marks):
return min(marks)"""Statistics for a list of marks."""
def average(marks):
return sum(marks) / len(marks)
def highest(marks):
return max(marks)

