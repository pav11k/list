

# задача 1
print("задача 1")
shop = ["хлеб", "молоко", "яйца"]
shop.append("сыр")
shop.insert(0, "вода")
shop.remove("молоко")
print("итоговый список:", shop)
print("длина:", len(shop))


# задача 2
print("\nзадача 2")
marks = [5, 4, 3, 5, 5, 4, 2]
total = 0
for m in marks:
    total += m
average = total / len(marks)
print("сумма оценок:", total)
print("средний балл:", f"{average:.2f}")


# задача 3
print("\nзадача 3")
nums = [17, -4, 32, 8, 32, 0, 15]
max_value = nums[0]
max_index = 0
for i in range(1, len(nums)):
    if nums[i] > max_value:
        max_value = nums[i]
        max_index = i
print("наибольший элемент:", max_value)
print("индекс первого вхождения:", max_index)


# задача 4
print("\nзадача 4")
nums = [3, 8, 15, 22, 7, 10, 0, 41]
evens = []
for x in nums:
    if x % 2 == 0:
        evens.append(x)
print("чётные числа:", evens)
print("количество:", len(evens))


# задача 5
print("\nзадача 5")
nums = [1, 2, 3, 4]
shifted = [nums[-1]]
for i in range(len(nums) - 1):
    shifted.append(nums[i])
print("исходный список:", nums)
print("после сдвига:", shifted)


# задача 6
print("\nзадача 6")
for nums in ([1, 3, 3, 7, 9], [2, 5, 4, 8], [6]):
    is_sorted = True
    for i in range(len(nums) - 1):
        if nums[i] > nums[i + 1]:
            is_sorted = False
            break
    print(nums, "->", "отсортирован" if is_sorted else "не отсортирован")
