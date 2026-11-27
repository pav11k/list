nums = [17, -4, 32, 8, 32, 0, 15]
max_num = nums[0]
max_index = 0
for i in range(1, len(nums)):
    if nums[i] > max_num:
        max_num = nums[i]
        max_index = i
print("максимум:", max_num, "| индекс первого вхождения:", max_index)