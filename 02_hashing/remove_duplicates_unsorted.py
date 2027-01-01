def remove_duplicates(nums):
    seen = set()
    list = []
    for num in nums:
        if num not in seen:
            seen.add(num)
            list.append(num)
        
    return list
print(remove_duplicates([4, 7, 4, 2, 7, 9]))