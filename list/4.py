nums = [3, 8, 15, 22, 7, 10, 0, 41]
evens = []
for x in nums:
    if x % 2 == 0:
        evens.append(x)
print("чётные числа:", evens)
print("количество:", len(evens))