

print("задача 1")
for shop in (["хлеб", "молоко", "яйца"], ["молоко"]):
    print("исходный список:", shop)
    shop.append("сыр")
    shop.insert(0, "вода")
    shop.remove("молоко")
    print("итоговый список:", shop, "| длина:", len(shop))



print("\nзадача 2")
for marks in ([5, 4, 3, 5, 5, 4, 2], [4]):
    print("оценки:", marks)
    total = 0
    for m in marks:
        total += m
    average = total / len(marks)
    print("сумма:", total, "| средний балл:", f"{average:.2f}")



print("\nзадача 3")
for nums in ([17, -4, 32, 8, 32, 0, 15], [-7]):
    print("список:", nums)
    max_value = nums[0]
    max_index = 0
    for i in range(1, len(nums)):
        if nums[i] > max_value:
            max_value = nums[i]
            max_index = i
    print("максимум:", max_value, "| индекс первого вхождения:", max_index)



print("\nзадача 4")
for nums in ([3, 8, 15, 22, 7, 10, 0, 41], [6]):
    print("исходный список:", nums)
    evens = []
    for x in nums:
        if x % 2 == 0:
            evens.append(x)
    print("чётные:", evens, "| количество:", len(evens))



print("\nзадача 5")

for nums in ([1, 2, 3, 4], [9]):
    shifted = [nums[-1]]
    for i in range(len(nums) - 1):
        shifted.append(nums[i])
    print("было:", nums, "| стало:", shifted)




print("\nзадача 6")
for nums in ([1, 3, 3, 7, 9], [2, 5, 4, 8], [6]):
    is_sorted = True
    for i in range(len(nums) - 1):
        if nums[i] > nums[i + 1]:
            is_sorted = False
            break
    print(nums, "->", "отсортирован" if is_sorted else "не отсортирован")