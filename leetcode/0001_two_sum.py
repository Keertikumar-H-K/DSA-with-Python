'''
def two_sum(nums, target):
   seen = {}
   for i ,num in enumerate(nums):
      needed = target - num

      if needed in seen:
          return [seen[needed],i]
      seen[num] = i
print(two_sum([2,7,11,4],9)) '''

#Q1. Find the second-largest number
#Write a Python program to find the second-largest number in a list without using sort() or max().numbers = [10, 25, 5, 40, 30]
def second_largest(nums):
    largest = float('-inf')
    second_largest = float('-inf')
    for num in nums:
        if num > largest:
           second_largest = largest
           largest = num
        elif num < largest and num > second_largest:
            second_largest = num
    return second_largest
print(second_largest([10,25,5,40,30]))        

#Q2. Find Armstrong numbers
#Write a program to print all Armstrong numbers between 1 and 1000 using loops.
def arm_strong(num):
    temp = num
    total = 0
    power = len(str(num))
    while temp > 0:
        digit = temp % 10
        total += digit ** power
        temp = temp//10
    return total == num
num = int(input("Enter the number:"))
result = arm_strong(num)
print(result)
