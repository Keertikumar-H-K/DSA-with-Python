def first_repeating(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return num
        else:
            seen.add(num)
    return -1        
print(first_repeating([4, 7, 2, 7, 4]))