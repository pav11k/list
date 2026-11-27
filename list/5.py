nums = [1, 2, 3, 4]
shifted = [nums[-1]]
for i in range(len(nums) - 1):
    shifted.append(nums[i])
print("новый список:", shifted)