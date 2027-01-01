def count_distinct(nums):
    seen = set()
    for num in nums:
        if num  not in seen:
            seen.add(num)
            
    return len(seen)
print(count_distinct([4, 7, 4, 2, 7, 9]))