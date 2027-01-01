def contains_duplicate(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        else:
            seen.add(num)
            
    return False
print(contains_duplicate([4, 2, 7, 9]))