def count_frequency(nums):
    freq = {}
    for num in nums:
        if num in freq:
            freq[num]+=1
        else:
            freq[num]=1
    return freq        
print(count_frequency([4, 7, 4, 2, 7, 4]))