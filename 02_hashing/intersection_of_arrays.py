def intersection(nums1, nums2):
    seen = set()
    new = set()
    for num in nums1:
        seen.add(num)
    for num in nums2:
        if num  in seen:
            new.add(num)
    return list(new)
print(intersection([1, 2, 2, 3], [2, 2, 4, 3])) 