for nums in ([1, 3, 3, 7, 9], [2, 5, 4, 8], [6]):
    is_sorted = True
    for i in range(len(nums) - 1):
        if nums[i] > nums[i + 1]:
            is_sorted = False
            break
    print(nums,  "отсортирован" if is_sorted else "не отсортирован")