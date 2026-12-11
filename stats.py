def pass_count(marks, pass_mark):
# TODO: read pass_mark from .env instead of the caller
count = 0
for mark in marks:
if mark >=from stats import average, highest, lowest
...
print("Lowest :", lowest(MARKS))def lowest(marks):
return min(marks)"""Statistics for a list of marks."""
def average(marks):
return sum(marks) / len(marks)
def highest(marks):
return max(marks)

