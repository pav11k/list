marks = [5, 4, 3, 5, 5, 4, 2]
total = 0
for m in marks:
    total += m
average = total / len(marks)
print("сумма оценок:", total)
print("средний балл:", f"{average:.2f}")