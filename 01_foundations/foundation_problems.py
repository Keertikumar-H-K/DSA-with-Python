# -*- coding: utf-8 -*-
"""
FOUNDATION DSA WITH PYTHON — QUESTIONS AND REFERENCE ANSWERS
============================================================
Prepared for interview revision before starting core DSA.

Contents:
  Days 1–6: 63 logged foundation exercise entries
  Separate full mocks: 10 questions (including a repeated question)
  Earlier unnumbered drills: 17 identifiable/reconstructed revision entries
  Pending Day 6 question: 1 reference solution for later practice
  Total: 91 reference entries, NOT 91 distinct independently solved problems.

The wording of early prompts was reconstructed from the available conversation.
Some exercises were solved with hints, repeated, skipped, or completed as
a dry run. The reference code is corrected, not a record of every original
attempt. Conditions such as empty-input return values are stated in each
question. The appendix contains no claim of independent completion.

HOW TO USE THIS FILE
-------------------
1. Open in VS Code and search by exercise ID (e.g., D3.07) or title.
2. Cover the answer and solve the question yourself first.
3. Copy an individual function and its example into a temporary practice
   file, or change the example call in the __main__ block at the bottom.
4. Do not paste all functions into one LeetCode submission. LeetCode may
   require a Solution class and a different function name.
5. Run this reference file with Python 3. No external packages are needed.

COMPLEXITY CONVENTIONS
----------------------
n = number of elements/characters (or upper bound for natural-number loops).
d = number of decimal digits; d = floor(log10(n)) + 1 for positive n.
Digit traversals are O(d), often written O(log n); zero is constant work.
Use the usual interview model of bounded-size numbers and count auxiliary
space unless noted. String-building answers count their additional list.
For repeated string concatenation, the general worst case can be O(n^2);
the string-building answers here use list append followed by join.
In-place exercises intentionally change their input list. Other solutions
do not change their input. A result of -1 or None is a sentinel only where
the question defines it.

QUICK PATTERN REMINDERS
----------------------
Counting: count = 0, increment by 1 only when the condition holds.
Accumulation: total = 0; multiplication uses product = 1.
Fixed reference: save first/last/target before traversal; do not update it.
Minimum/maximum: update the best value; save old value before replacing it
when tracking two extremes. Missing results must use the required sentinel.
Index loop: for i in range(len(nums)) -> i is index, nums[i] is value.
Prev: range(1, len(nums)); next: range(len(nums)-1);
both neighbors: range(1, len(nums)-1).
Pairs: nested j starts at i+1 to avoid self-pairing and reversed pairs.
Frequency: inner j starts at 0; reset freq for each outer-loop element.
Early return: return only when the answer is known; otherwise finish loop.
Digit arithmetic: n % 10 extracts last digit; n //= 10 removes it.
String filters: isascii/isalpha or explicit membership; int(ch) for digits.
String building: list.append(ch), then "".join(list).
"""

# ============================================================================
# DAY 1 — Counting, accumulation and averages (11 exercises)
# ============================================================================

# D1.01 — Count Positive Numbers
# Question: Return the number of elements strictly greater than zero.
# Time: O(n) | Space: O(1)
# Example: count_positive([-5, 3, 0, 7, -2]) -> 2
# Example: count_positive([]) -> 0

def count_positive(nums):
    count = 0
    for num in nums:
        if num > 0:
            count += 1
    return count


# D1.02 — Count Numbers Divisible by Both 3 and 5
# Question: Count elements divisible by both 3 and 5, including zero if present.
# Time: O(n) | Space: O(1)
# Example: count_divisible_by_3_and_5([3, 5, 15, 30, 7, 45]) -> 3
# Example: count_divisible_by_3_and_5([0, -15, 1]) -> 2

def count_divisible_by_3_and_5(nums):
    count = 0
    for num in nums:
        if num % 3 == 0 and num % 5 == 0:
            count += 1
    return count


# D1.03 — Count Elements Within an Inclusive Range
# Question: Count numbers satisfying low <= num <= high. Assume low <= high.
# Time: O(n) | Space: O(1)
# Example: count_in_range([2, 5, 8, 10, 15, 20], 5, 15) -> 4

def count_in_range(nums, low, high):
    count = 0
    for num in nums:
        if low <= num <= high:
            count += 1
    return count


# D1.04 — Count Elements Outside a Range
# Question: Count numbers strictly below low or strictly above high. Assume low <= high.
# Time: O(n) | Space: O(1)
# Example: count_outside_range([2, 5, 8, 10, 15, 20], 5, 15) -> 2

def count_outside_range(nums, low, high):
    count = 0
    for num in nums:
        if num < low or num > high:
            count += 1
    return count


# D1.05 — Sum of Positive Elements
# Question: Return the sum of all strictly positive elements; ignore zero and negatives.
# Time: O(n) | Space: O(1)
# Example: sum_positive([-2, 5, 0, 8, -3, 4]) -> 17
# Example: sum_positive([]) -> 0

def sum_positive(nums):
    total = 0
    for num in nums:
        if num > 0:
            total += num
    return total


# D1.06 — Even Sum Minus Odd Sum
# Question: Return the sum of even elements minus the sum of odd elements.
# Time: O(n) | Space: O(1)
# Example: sum_difference([1, 2, 3, 4, 5, 6]) -> 3

def sum_difference(nums):
    even_sum = 0
    odd_sum = 0
    for num in nums:
        if num % 2 == 0:
            even_sum += num
        else:
            odd_sum += num
    return even_sum - odd_sum


# D1.07 — Average of Positive Numbers
# Question: Return the arithmetic mean of the positive elements. Return 0 if there are none.
# Time: O(n) | Space: O(1)
# Example: average_positive([-2, 5, 0, 8, -3, 5]) -> 6.0
# Example: average_positive([-2, 0]) -> 0

def average_positive(nums):
    total = 0
    count = 0
    for num in nums:
        if num > 0:
            total += num
            count += 1
    if count == 0:
        return 0
    return total / count


# D1.08 — Average of Even Numbers
# Question: Return the arithmetic mean of even elements, or 0 if none exist. Zero is even.
# Time: O(n) | Space: O(1)
# Example: average_even([-2, 5, 0, 8, -3, 5]) -> 2.0
# Example: average_even([1, 3]) -> 0

def average_even(nums):
    total = 0
    count = 0
    for num in nums:
        if num % 2 == 0:
            total += num
            count += 1
    if count == 0:
        return 0
    return total / count


# D1.09 — Sum of Numbers Divisible by 3 but Not by 5
# Question: Sum all elements divisible by 3 and not divisible by 5.
# Time: O(n) | Space: O(1)
# Example: sum_divisible_by_3_not_5([-3, -6, 15, 9]) -> 0
# Example: sum_divisible_by_3_not_5([3, 6, 15]) -> 9

def sum_divisible_by_3_not_5(nums):
    total = 0
    for num in nums:
        if num % 3 == 0 and num % 5 != 0:
            total += num
    return total


# D1.10 — Count Elements Above the Average
# Question: Compute the whole-array average first, then count elements strictly above it. Empty input returns 0.
# Time: O(n) | Space: O(1)
# Example: count_above_average([2, 4, 6, 8, 10]) -> 2
# Example: count_above_average([]) -> 0

def count_above_average(nums):
    if len(nums) == 0:
        return 0
    total = 0
    for num in nums:
        total += num
    average = total / len(nums)
    count = 0
    for num in nums:
        if num > average:
            count += 1
    return count


# D1.11 — Count Elements Below the Average
# Question: Compute the whole-array average first, then count elements strictly below it. Empty input returns 0.
# Time: O(n) | Space: O(1)
# Example: count_below_average([2, 4, 6, 8, 10]) -> 2
# Example: count_below_average([]) -> 0

def count_below_average(nums):
    if len(nums) == 0:
        return 0
    total = 0
    for num in nums:
        total += num
    average = total / len(nums)
    count = 0
    for num in nums:
        if num < average:
            count += 1
    return count


# ============================================================================
# DAY 2 — While loops and number manipulation (11 exercises, including one dry run)
# ============================================================================

# D2.01 — Count Occurrences of the Largest Element (Dry-run Revision)
# Question: Return how many times the largest element occurs. Empty input returns 0. Reset the counter when a new maximum appears.
# Time: O(n) | Space: O(1)
# Example: count_largest([2, 5, 5, 8]) -> 1
# Example: count_largest([7, 7, 7]) -> 3
# Example: count_largest([]) -> 0

def count_largest(nums):
    largest = float('-inf')
    count = 0
    for num in nums:
        if num > largest:
            largest = num
            count = 1
        elif num == largest:
            count += 1
    return count


# D2.02 — Count Occurrences of the Smallest Element
# Question: Return the number of occurrences of the minimum element, or 0 for an empty list.
# Time: O(n) | Space: O(1)
# Example: count_smallest([4, 2, 7, 2, 5]) -> 2
# Example: count_smallest([]) -> 0

def count_smallest(nums):
    smallest = float('inf')
    count = 0
    for num in nums:
        if num < smallest:
            smallest = num
            count = 1
        elif num == smallest:
            count += 1
    return count


# D2.03 — Sum of Natural Numbers
# Question: Given n >= 0, sum the integers 1 through n using a while loop, not a formula.
# Time: O(n) | Space: O(1)
# Example: sum_natural(5) -> 15
# Example: sum_natural(0) -> 0

def sum_natural(n):
    total = 0
    while n > 0:
        total += n
        n -= 1
    return total


# D2.04 — Count Even Natural Numbers
# Question: Count even integers between 1 and n inclusive, using a while loop. n >= 0.
# Time: O(n) | Space: O(1)
# Example: count_even_natural(10) -> 5
# Example: count_even_natural(0) -> 0

def count_even_natural(n):
    count = 0
    while n > 0:
        if n % 2 == 0:
            count += 1
        n -= 1
    return count


# D2.05 — Sum of Digits
# Question: Return the sum of all decimal digits of a non-negative integer without converting to a string.
# Time: O(d) = O(log n) for positive n | Space: O(1)
# Example: sum_digits(507) -> 12
# Example: sum_digits(0) -> 0

def sum_digits(n):
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total


# D2.06 — Count Even Digits
# Question: Count even digits of a positive integer; the extended reference also treats 0 as one even digit.
# Time: O(d) | Space: O(1)
# Example: count_even_digits(2024) -> 4
# Example: count_even_digits(507) -> 1
# Example: count_even_digits(0) -> 1

def count_even_digits(n):
    if n == 0:
        return 1
    count = 0
    while n > 0:
        digit = n % 10
        if digit % 2 == 0:
            count += 1
        n //= 10
    return count


# D2.07 — Largest Digit
# Question: Return the largest decimal digit of a non-negative integer. No string conversion or max().
# Time: O(d) | Space: O(1)
# Example: largest_digit(5832) -> 8
# Example: largest_digit(0) -> 0

def largest_digit(n):
    largest = 0
    while n > 0:
        digit = n % 10
        if digit > largest:
            largest = digit
        n //= 10
    return largest


# D2.08 — Reverse an Integer
# Question: Reverse the digits of a non-negative integer without string conversion. Leading zeros in the reversed number disappear.
# Time: O(d) | Space: O(1)
# Example: reverse_number(1200) -> 21
# Example: reverse_number(507) -> 705

def reverse_number(n):
    rev = 0
    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n //= 10
    return rev


# D2.09 — Palindrome Number
# Question: Return True if a non-negative integer reads the same forwards and backwards. Do not convert to a string.
# Time: O(d) | Space: O(1)
# Example: is_palindrome_number(1221) -> True
# Example: is_palindrome_number(120) -> False
# Example: is_palindrome_number(0) -> True

def is_palindrome_number(n):
    original = n
    rev = 0
    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n //= 10
    return rev == original


# D2.10 — Product of Non-Zero Digits (Mini Mock)
# Question: Return the product of non-zero digits of a positive integer. Skip zeros.
# Time: O(d) | Space: O(1)
# Example: product_digits(2053) -> 30
# Example: product_digits(1000) -> 1

def product_digits(n):
    product = 1
    while n > 0:
        digit = n % 10
        if digit != 0:
            product *= digit
        n //= 10
    return product


# D2.11 — Difference Between Largest and Smallest Digit (Mini Mock)
# Question: Return max digit minus min digit of a non-negative integer. For 0, return 0.
# Time: O(d) | Space: O(1)
# Example: digit_difference(5832) -> 6
# Example: digit_difference(9024) -> 9
# Example: digit_difference(0) -> 0

def digit_difference(n):
    if n == 0:
        return 0
    largest = float('-inf')
    smallest = float('inf')
    while n > 0:
        digit = n % 10
        if digit > largest:
            largest = digit
        if digit < smallest:
            smallest = digit
        n //= 10
    return largest - smallest


# ============================================================================
# DAY 3 — Indexing, adjacent elements and in-place updates (16 exercises)
# ============================================================================

# D3.01 — Count Elements Greater Than Previous Element
# Question: Count elements strictly greater than their immediate predecessor. The first element has no predecessor.
# Time: O(n) | Space: O(1)
# Example: count_greater_than_previous([4, 7, 2, 9, 12]) -> 3
# Example: count_greater_than_previous([]) -> 0

def count_greater_than_previous(nums):
    count = 0
    for i in range(1, len(nums)):
        if nums[i] > nums[i - 1]:
            count += 1
    return count


# D3.02 — Sum Elements at Even Indices
# Question: Return the sum of values at indices 0, 2, 4, and so on.
# Time: O(n) | Space: O(1)
# Example: sum_even_indices([10, 20, 30, 40, 50]) -> 90
# Example: sum_even_indices([]) -> 0

def sum_even_indices(nums):
    total = 0
    for i in range(0, len(nums), 2):
        total += nums[i]
    return total


# D3.03 — First Occurrence Index (Linear Search)
# Question: Return the zero-based index of the first target match, or -1 if absent. Do not use index().
# Time: O(n) worst case | Space: O(1)
# Example: find_first_index([10, 20, 30, 20], 20) -> 1
# Example: find_first_index([], 5) -> -1

def find_first_index(nums, target):
    for i in range(len(nums)):
        if nums[i] == target:
            return i
    return -1


# D3.04 — Last Occurrence Index
# Question: Return the last zero-based index of target, or -1 if absent.
# Time: O(n) | Space: O(1)
# Example: find_last_index([10, 20, 30, 20], 20) -> 3
# Example: find_last_index([], 5) -> -1

def find_last_index(nums, target):
    last_index = -1
    for i in range(len(nums)):
        if nums[i] == target:
            last_index = i
    return last_index


# D3.05 — First Index of Largest Element
# Question: Return the first index of the maximum value, or -1 for an empty list.
# Time: O(n) | Space: O(1)
# Example: find_largest_index([8, 3, 8, 5]) -> 0
# Example: find_largest_index([-5, -2, -8]) -> 1
# Example: find_largest_index([]) -> -1

def find_largest_index(nums):
    largest = float('-inf')
    largest_index = -1
    for i in range(len(nums)):
        if nums[i] > largest:
            largest = nums[i]
            largest_index = i
    return largest_index


# D3.06 — First Index of Smallest Element
# Question: Return the first index of the minimum value, or -1 for an empty list.
# Time: O(n) | Space: O(1)
# Example: find_smallest_index([8, 3, 3, 5]) -> 1
# Example: find_smallest_index([]) -> -1

def find_smallest_index(nums):
    smallest = float('inf')
    smallest_index = -1
    for i in range(len(nums)):
        if nums[i] < smallest:
            smallest = nums[i]
            smallest_index = i
    return smallest_index


# D3.07 — Check Whether Array Is Sorted
# Question: Return True when values are non-decreasing. Equal adjacent values are allowed. Empty and single arrays are sorted.
# Time: O(n) worst case | Space: O(1)
# Example: is_sorted([1, 2, 2, 3]) -> True
# Example: is_sorted([1, 5, 3, 4]) -> False
# Example: is_sorted([]) -> True

def is_sorted(nums):
    for i in range(1, len(nums)):
        if nums[i] < nums[i - 1]:
            return False
    return True


# D3.08 — Replace Negative Values with Zero
# Question: Replace negative elements in-place with 0 and return the original list.
# Time: O(n) | Space: O(1)
# Example: replace_negatives([-3, 5, -2, 0, 8]) -> [0, 5, 0, 0, 8]

def replace_negatives(nums):
    for i in range(len(nums)):
        if nums[i] < 0:
            nums[i] = 0
    return nums


# D3.09 — Double Elements at Odd Indices
# Question: Multiply only elements at odd indices by 2, modifying the list in-place.
# Time: O(n) | Space: O(1)
# Example: double_odd_indices([10, 20, 30, 40, 50]) -> [10, 40, 30, 80, 50]
# Example: double_odd_indices([]) -> []

def double_odd_indices(nums):
    for i in range(1, len(nums), 2):
        nums[i] *= 2
    return nums


# D3.10 — Count Equal Adjacent Pairs (Mini Mock)
# Question: Count indices i >= 1 for which nums[i] equals nums[i-1].
# Time: O(n) | Space: O(1)
# Example: count_equal_adjacent([2, 2, 5, 5, 5, 8]) -> 3
# Example: count_equal_adjacent([7]) -> 0

def count_equal_adjacent(nums):
    count = 0
    for i in range(1, len(nums)):
        if nums[i] == nums[i - 1]:
            count += 1
    return count


# D3.11 — Last Index of Smallest Element (Mini Mock)
# Question: Return the last occurrence index of the smallest value, or -1 if empty.
# Time: O(n) | Space: O(1)
# Example: last_smallest_index([12, 5, 28, 5, 16]) -> 3
# Example: last_smallest_index([]) -> -1

def last_smallest_index(nums):
    smallest = float('inf')
    smallest_index = -1
    for i in range(len(nums)):
        if nums[i] <= smallest:
            smallest = nums[i]
            smallest_index = i
    return smallest_index


# D3.12 — Count Peaks (Extra Practice 1)
# Question: Count interior elements strictly greater than both neighbors. Endpoints are not peaks.
# Time: O(n) | Space: O(1)
# Example: count_peaks([1, 3, 2, 5, 4]) -> 2
# Example: count_peaks([1, 2, 3]) -> 0

def count_peaks(nums):
    count = 0
    for i in range(1, len(nums) - 1):
        if nums[i] > nums[i - 1] and nums[i] > nums[i + 1]:
            count += 1
    return count


# D3.13 — Count Valleys (Extra Practice 2)
# Question: Count interior elements strictly smaller than both neighbors. Endpoints are not valleys.
# Time: O(n) | Space: O(1)
# Example: count_valleys([5, 2, 8, 3, 9]) -> 2
# Example: count_valleys([]) -> 0

def count_valleys(nums):
    count = 0
    for i in range(1, len(nums) - 1):
        if nums[i] < nums[i - 1] and nums[i] < nums[i + 1]:
            count += 1
    return count


# D3.14 — Count Adjacent Pairs with Target Sum (Extra Practice 3)
# Question: Count neighboring pairs whose sum equals target. Overlapping adjacent pairs count independently.
# Time: O(n) | Space: O(1)
# Example: count_adjacent_pairs([1, 4, 2, 3, 2], 5) -> 3
# Example: count_adjacent_pairs([5], 5) -> 0

def count_adjacent_pairs(nums, target):
    count = 0
    for i in range(len(nums) - 1):
        if nums[i] + nums[i + 1] == target:
            count += 1
    return count


# D3.15 — Index of Maximum Adjacent Pair Sum (Extra Practice 4)
# Question: Return the earliest starting index of an adjacent pair with maximum sum. If fewer than two elements, return -1.
# Time: O(n) | Space: O(1)
# Example: max_adjacent_pair_index([1, 4, 9, 2]) -> 1
# Example: max_adjacent_pair_index([2, 2, 2]) -> 0
# Example: max_adjacent_pair_index([]) -> -1

def max_adjacent_pair_index(nums):
    largest = float('-inf')
    index = -1
    for i in range(len(nums) - 1):
        pair_sum = nums[i] + nums[i + 1]
        if pair_sum > largest:
            largest = pair_sum
            index = i
    return index


# D3.16 — Replace with Adjacent Sum (Extra Practice 5)
# Question: In-place, replace each element except the last with its original value plus its original next neighbor. Leave the last unchanged.
# Time: O(n) | Space: O(1)
# Example: replace_with_adjacent_sum([1, 4, 9, 2]) -> [5, 13, 11, 2]
# Example: replace_with_adjacent_sum([]) -> []

def replace_with_adjacent_sum(nums):
    for i in range(len(nums) - 1):
        nums[i] = nums[i] + nums[i + 1]
    return nums


# ============================================================================
# DAY 4 — Nested loops and frequency counting (11 exercises)
# ============================================================================

# D4.01 — Last Index of Smallest Positive Element
# Question: Return the last index of the smallest strictly positive element, or -1 if none exists.
# Time: O(n) | Space: O(1)
# Example: last_smallest_positive_index([4, 2, -3, 2, 8, 0]) -> 3
# Example: last_smallest_positive_index([-3, 0, -1]) -> -1

def last_smallest_positive_index(nums):
    smallest = float('inf')
    index = -1
    for i in range(len(nums)):
        if nums[i] > 0 and nums[i] <= smallest:
            smallest = nums[i]
            index = i
    return index


# D4.02 — Print All Pairs
# Question: Print each pair of values at distinct indices i < j. Do not repeat reversed pairs. This is a printing function, not a list-building function.
# Time: O(n^2) | Space: O(1)
# Example: print_pairs([10, 20, 30]) prints 10 20; 10 30; 20 30

def print_pairs(nums):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            print(nums[i], nums[j])


# D4.03 — Count Pairs with Target Sum
# Question: Count all index pairs i < j whose values sum to target. Repeated values at different indices count separately.
# Time: O(n^2) | Space: O(1)
# Example: count_pairs([1, 2, 3, 4, 5], 6) -> 2
# Example: count_pairs([2, 2, 2], 4) -> 3

def count_pairs(nums, target):
    count = 0
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                count += 1
    return count


# D4.04 — Two Sum — Brute Force
# Question: Return two distinct indices of any pair whose values sum to target. If none exists, return an empty list. This is the foundation solution, not the optimized hashing solution.
# Time: O(n^2) worst case | Space: O(1) auxiliary
# Example: two_sum_brute([3, 2, 4], 6) -> [1, 2]
# Example: two_sum_brute([1, 2, 3], 10) -> []

def two_sum_brute(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []


# D4.05 — Contains Duplicate — Brute Force
# Question: Return True if any two distinct indices contain the same value. Do not use hashing or sorting yet.
# Time: O(n^2) worst case | Space: O(1)
# Example: contains_duplicate_brute([1, 2, 3, 1]) -> True
# Example: contains_duplicate_brute([1, 2, 3]) -> False
# Example: contains_duplicate_brute([]) -> False

def contains_duplicate_brute(nums):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] == nums[j]:
                return True
    return False


# D4.06 — Count Inversion Pairs — Brute Force
# Question: Count index pairs i < j for which nums[i] > nums[j]. Equal values do not count.
# Time: O(n^2) | Space: O(1)
# Example: count_inversions([4, 3, 2, 1]) -> 6
# Example: count_inversions([2, 2, 1]) -> 2

def count_inversions(nums):
    count = 0
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] > nums[j]:
                count += 1
    return count


# D4.07 — Maximum Product of Two Elements
# Question: Return the maximum product of any two distinct indices. Return None if fewer than two elements. Use brute-force pair traversal.
# Time: O(n^2) | Space: O(1)
# Example: max_product([-10, -3, 2, 5]) -> 30
# Example: max_product([-4, 3]) -> -12
# Example: max_product([7]) -> None

def max_product(nums):
    if len(nums) < 2:
        return None
    largest = float('-inf')
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            product = nums[i] * nums[j]
            if product > largest:
                largest = product
    return largest


# D4.08 — First Non-Repeating Array Element
# Question: Return the first value appearing exactly once in the whole array, or None if no such value exists. Use nested loops.
# Time: O(n^2) worst case | Space: O(1)
# Example: first_unique([4, 5, 4, 7, 5]) -> 7
# Example: first_unique([2, 2]) -> None
# Example: first_unique([]) -> None

def first_unique(nums):
    for i in range(len(nums)):
        freq = 0
        for j in range(len(nums)):
            if nums[i] == nums[j]:
                freq += 1
        if freq == 1:
            return nums[i]
    return None


# D4.09 — Most Frequent Element (Completed on Revision)
# Question: Return the value with the highest frequency. Break ties by earliest occurrence. Return None if empty. Use nested loops.
# Time: O(n^2) | Space: O(1)
# Example: most_frequent([2, 9, 2, 9, 9, 5]) -> 9
# Example: most_frequent([7, 4, 4, 7]) -> 7
# Example: most_frequent([]) -> None

def most_frequent(nums):
    max_count = 0
    best = None
    for i in range(len(nums)):
        freq = 0
        for j in range(len(nums)):
            if nums[i] == nums[j]:
                freq += 1
        if freq > max_count:
            max_count = freq
            best = nums[i]
    return best


# D4.10 — Count Equal Pairs (Mini Mock)
# Question: Count index pairs i < j containing equal values. Count each pair exactly once.
# Time: O(n^2) | Space: O(1)
# Example: count_equal_pairs([1, 2, 3, 1, 1, 3]) -> 4
# Example: count_equal_pairs([2, 2, 2, 2]) -> 6
# Example: count_equal_pairs([]) -> 0

def count_equal_pairs(nums):
    count = 0
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] == nums[j]:
                count += 1
    return count


# D4.11 — Count Non-Repeating Elements (Mini Mock)
# Question: Return the number of elements appearing exactly once in the entire array. Use nested loops.
# Time: O(n^2) | Space: O(1)
# Example: count_unique([4, 5, 4, 7, 5, 9]) -> 2
# Example: count_unique([2, 2, 2]) -> 0
# Example: count_unique([]) -> 0

def count_unique(nums):
    unique_count = 0
    for i in range(len(nums)):
        freq = 0
        for j in range(len(nums)):
            if nums[i] == nums[j]:
                freq += 1
        if freq == 1:
            unique_count += 1
    return unique_count


# ============================================================================
# DAY 5 — Strings (11 exercises)
# ============================================================================

# D5.01 — Count Vowels
# Question: Count vowels a, e, i, o, u in both cases, ignoring all other characters.
# Time: O(n) | Space: O(1)
# Example: count_vowels("Hello World") -> 3
# Example: count_vowels("AEIOU") -> 5
# Example: count_vowels("123!") -> 0

def count_vowels(s):
    count = 0
    for ch in s:
        if ch in "aeiouAEIOU":
            count += 1
    return count


# D5.02 — Count Consonants
# Question: Count English letters that are not vowels. Ignore punctuation, digits and spaces. The explicit alphabet check also excludes non-English letters.
# Time: O(n) | Space: O(1)
# Example: count_consonants("Hello World") -> 7
# Example: count_consonants("a1B!c") -> 2
# Example: count_consonants("123!") -> 0

def count_consonants(s):
    count = 0
    for ch in s:
        if ch.isascii() and ch.isalpha() and ch not in "aeiouAEIOU":
            count += 1
    return count


# D5.03 — Count Digits in a String
# Question: Count ASCII digits 0 through 9, ignoring all other characters.
# Time: O(n) | Space: O(1)
# Example: count_digits("Python123") -> 3
# Example: count_digits("") -> 0
# Example: count_digits("²") -> 0

def count_digits(s):
    count = 0
    for ch in s:
        if ch in "0123456789":
            count += 1
    return count


# D5.04 — Sum Digits in a String
# Question: Sum individual ASCII digit values, not entire digit sequences. Ignore other characters.
# Time: O(n) | Space: O(1)
# Example: sum_digits_in_string("a1b2c3") -> 6
# Example: sum_digits_in_string("9a0b5") -> 14
# Example: sum_digits_in_string("Hello") -> 0

def sum_digits_in_string(s):
    total = 0
    for ch in s:
        if ch in "0123456789":
            total += int(ch)
    return total


# D5.05 — Remove Vowels — List and Join
# Question: Return a string without vowels, preserving every other character and its position relative to the others. Do not use replace() or regex.
# Time: O(n) | Space: O(n)
# Example: remove_vowels("Hello World") -> "Hll Wrld"
# Example: remove_vowels("a1B!c") -> "1B!c"
# Example: remove_vowels("") -> ""

def remove_vowels(s):
    result = []
    for ch in s:
        if ch not in "aeiouAEIOU":
            result.append(ch)
    return "".join(result)


# D5.06 — Extract Digits from String
# Question: Return a string containing only ASCII digits in the original order. Retain leading zeros.
# Time: O(n) | Space: O(n)
# Example: extract_digits("abc123d45") -> "12345"
# Example: extract_digits("a0b7") -> "07"

def extract_digits(s):
    result = []
    for ch in s:
        if ch in "0123456789":
            result.append(ch)
    return "".join(result)


# D5.07 — Find First Vowel Index
# Question: Return the zero-based index of the first vowel, or -1 if no vowel exists.
# Time: O(n) worst case | Space: O(1)
# Example: first_vowel_index("Python") -> 4
# Example: first_vowel_index("rhythm") -> -1
# Example: first_vowel_index("") -> -1

def first_vowel_index(s):
    for i in range(len(s)):
        if s[i] in "aeiouAEIOU":
            return i
    return -1


# D5.08 — Find Last Digit Index
# Question: Return the last index of an ASCII digit in the string, or -1 if absent.
# Time: O(n) | Space: O(1)
# Example: last_digit_index("a1b2c") -> 3
# Example: last_digit_index("Hello") -> -1

def last_digit_index(s):
    last_index = -1
    for i in range(len(s)):
        if s[i] in "0123456789":
            last_index = i
    return last_index


# D5.09 — First Non-Repeating Character — Brute Force
# Question: Return the first character appearing exactly once in the entire string. Case-sensitive; return None if no match. Use nested loops.
# Time: O(n^2) worst case | Space: O(1)
# Example: first_unique_char("loveleetcode") -> "v"
# Example: first_unique_char("aabb") -> None
# Example: first_unique_char("aAb") -> "a"

def first_unique_char(s):
    for i in range(len(s)):
        freq = 0
        for j in range(len(s)):
            if s[i] == s[j]:
                freq += 1
        if freq == 1:
            return s[i]
    return None


# D5.10 — Sum Digits at Even Indices (Mini Mock)
# Question: Sum individual ASCII digit values at even indices only; ignore other characters.
# Time: O(n) | Space: O(1)
# Example: sum_even_index_digits("3a7b2") -> 12
# Example: sum_even_index_digits("a1b2c3") -> 0
# Example: sum_even_index_digits("") -> 0

def sum_even_index_digits(s):
    total = 0
    for i in range(0, len(s), 2):
        if s[i] in "0123456789":
            total += int(s[i])
    return total


# D5.11 — Extract Consonants (Mini Mock)
# Question: Return only English consonants, preserving order and case. Ignore digits, vowels, spaces and punctuation.
# Time: O(n) | Space: O(n)
# Example: extract_consonants("Hello World123!") -> "HllWrld"
# Example: extract_consonants("a1B!c") -> "Bc"
# Example: extract_consonants("") -> ""

def extract_consonants(s):
    word = []
    for ch in s:
        if ch.isascii() and ch.isalpha() and ch not in "aeiouAEIOU":
            word.append(ch)
    return "".join(word)


# ============================================================================
# DAY 6 — Mixed revision (3 completed exercises)
# ============================================================================

# D6.01 — Sum Digits Greater Than the Last Digit
# Question: Sum digits strictly greater than the original last digit. Preserve that reference outside the loop. n >= 0.
# Time: O(d) | Space: O(1)
# Example: sum_greater_digits(5832) -> 16
# Example: sum_greater_digits(9284) -> 17
# Example: sum_greater_digits(0) -> 0

def sum_greater_digits(n):
    total = 0
    last = n % 10
    while n > 0:
        digit = n % 10
        if digit > last:
            total += digit
        n //= 10
    return total


# D6.02 — Count Occurrences of the Last Digit
# Question: Return how many times the original last digit appears in the non-negative number. Zero contains one digit.
# Time: O(d) | Space: O(1)
# Example: count_last_digit(12232) -> 3
# Example: count_last_digit(5050) -> 2
# Example: count_last_digit(0) -> 1

def count_last_digit(n):
    if n == 0:
        return 1
    count = 0
    last = n % 10
    while n > 0:
        digit = n % 10
        if digit == last:
            count += 1
        n //= 10
    return count


# D6.03 — Second Smallest Distinct Element
# Question: Return the second smallest distinct value in one pass. Return -1 if it does not exist; no sort or additional collection.
# Time: O(n) | Space: O(1)
# Example: second_smallest([12, 5, 28, 9, 16]) -> 9
# Example: second_smallest([5, 2, 2, 8, 5]) -> 5
# Example: second_smallest([7, 7, 7]) -> -1
# Example: second_smallest([]) -> -1

def second_smallest(nums):
    first = float('inf')
    second = float('inf')
    for num in nums:
        if num < first:
            second = first
            first = num
        elif num != first and num < second:
            second = num
    if second == float('inf'):
        return -1
    return second


# ============================================================================
# EXTRA FULL MOCK — Days 1 & 2 (5 questions)
# ============================================================================

# M12.01 — Sum Greater Than Last Element
# Question: Sum every array element strictly greater than the last element. Return 0 if the array is empty.
# Time: O(n) | Space: O(1)
# Example: sum_greater_than_last([4, 12, 3, 9, 5]) -> 21
# Example: sum_greater_than_last([-2, -8, -1, -5]) -> -3
# Example: sum_greater_than_last([]) -> 0

def sum_greater_than_last(nums):
    if not nums:
        return 0
    total = 0
    last = nums[-1]
    for num in nums:
        if num > last:
            total += num
    return total


# M12.02 — Even Digit Sum Minus Odd Digit Sum
# Question: For n >= 0, return the sum of even digits minus the sum of odd digits. No string conversion.
# Time: O(d) | Space: O(1)
# Example: digit_sum_difference(123456) -> 3
# Example: digit_sum_difference(135) -> -9
# Example: digit_sum_difference(0) -> 0

def digit_sum_difference(n):
    even = 0
    odd = 0
    while n > 0:
        digit = n % 10
        if digit % 2 == 0:
            even += digit
        else:
            odd += digit
        n //= 10
    return even - odd


# M12.03 — Count Occurrences of Largest Even Element
# Question: Count occurrences of the largest even element using a single scan. Return 0 if no even element exists.
# Time: O(n) | Space: O(1)
# Example: count_largest_even([2, 8, 4, 8, 15, 6]) -> 2
# Example: count_largest_even([-4, -2, -6, -2]) -> 2
# Example: count_largest_even([3, 5, 7]) -> 0

def count_largest_even(nums):
    largest = float('-inf')
    count = 0
    for num in nums:
        if num % 2 == 0:
            if num > largest:
                largest = num
                count = 1
            elif num == largest:
                count += 1
    return count


# M12.04 — Count Digits Greater Than Last Digit
# Question: For n >= 0, count digits strictly greater than the original last digit. Do not update the reference digit during traversal.
# Time: O(d) | Space: O(1)
# Example: count_greater_digits(5832) -> 3
# Example: count_greater_digits(1200) -> 2
# Example: count_greater_digits(0) -> 0

def count_greater_digits(n):
    count = 0
    last = n % 10
    while n > 0:
        digit = n % 10
        if digit > last:
            count += 1
        n //= 10
    return count


# M12.05 — Second Smallest Distinct Element (Repeat of D6.03)
# Question: The earlier mock asked for this same task: return the second smallest distinct value or -1. The full standalone reference is in D6.03 above.
# Time: O(n) | Space: O(1)
# Example: mock_second_smallest([-5, -2, -8, -8]) -> -5
# Example: mock_second_smallest([7, 7, 7]) -> -1

def mock_second_smallest(nums):
    first = float('inf')
    second = float('inf')
    for num in nums:
        if num < first:
            second = first
            first = num
        elif num != first and num < second:
            second = num
    if second == float('inf'):
        return -1
    return second


# ============================================================================
# EXTRA FULL MOCK — Day 3 (5 questions)
# ============================================================================

# M3.01 — Sum Positive Values at Odd Indices
# Question: Sum strictly positive values at odd indices, ignoring all other positions and values.
# Time: O(n) | Space: O(1)
# Example: sum_positive_odd_indices([4, -3, 9, 5, 8, 2]) -> 7
# Example: sum_positive_odd_indices([]) -> 0

def sum_positive_odd_indices(nums):
    total = 0
    for i in range(1, len(nums), 2):
        if nums[i] > 0:
            total += nums[i]
    return total


# M3.02 — First Valley Index
# Question: Return the first interior index whose value is strictly less than both immediate neighbors, or -1 if none.
# Time: O(n) worst case | Space: O(1)
# Example: first_valley_index([5, 2, 8, 3, 9]) -> 1
# Example: first_valley_index([1, 2, 3]) -> -1

def first_valley_index(nums):
    for i in range(1, len(nums) - 1):
        if nums[i] < nums[i - 1] and nums[i] < nums[i + 1]:
            return i
    return -1


# M3.03 — Replace Elements Greater Than Target with Their Indices
# Question: Modify the original list in place: replace every value strictly greater than target with its index.
# Time: O(n) | Space: O(1)
# Example: replace_with_index([10, 3, 20, 8, 15], 9) -> [0, 3, 2, 8, 4]
# Example: replace_with_index([-5, -2, -8], -4) -> [-5, 1, -8]

def replace_with_index(nums, target):
    for i in range(len(nums)):
        if nums[i] > target:
            nums[i] = i
    return nums


# M3.04 — Last Index of Minimum Adjacent Pair Sum
# Question: Return the last starting index among pairs with the smallest adjacent sum. Return -1 if no pair exists. Do not change the input.
# Time: O(n) | Space: O(1)
# Example: min_adjacent_pair_index([4, 2, 3, 2]) -> 2
# Example: min_adjacent_pair_index([7]) -> -1
# Example: min_adjacent_pair_index([]) -> -1

def min_adjacent_pair_index(nums):
    smallest = float('inf')
    last = -1
    for i in range(len(nums) - 1):
        pair_sum = nums[i] + nums[i + 1]
        if pair_sum <= smallest:
            smallest = pair_sum
            last = i
    return last


# M3.05 — Last Index of Largest Odd Element
# Question: Return the last index of the maximum odd value, or -1 if no odd value exists.
# Time: O(n) | Space: O(1)
# Example: last_largest_odd_index([3, 8, 7, 12, 7, 2]) -> 4
# Example: last_largest_odd_index([2, 4, 6]) -> -1
# Example: last_largest_odd_index([]) -> -1

def last_largest_odd_index(nums):
    largest = float('-inf')
    index = -1
    for i in range(len(nums)):
        if nums[i] % 2 != 0 and nums[i] >= largest:
            largest = nums[i]
            index = i
    return index


# ============================================================================
# EARLIER UNNUMBERED FOUNDATION DRILLS (17 identifiable exercises; prompts reconstructed or clarified)
# ============================================================================

# A.01 — Count Even and Odd Elements
# Question: Return two counts as (even_count, odd_count). Zero is even.
# Time: O(n) | Space: O(1)
# Example: count_even_and_odd([1, 2, 3, 4, 5, 6]) -> (3, 3)
# Example: count_even_and_odd([]) -> (0, 0)

def count_even_and_odd(nums):
    even = 0
    odd = 0
    for num in nums:
        if num % 2 == 0:
            even += 1
        else:
            odd += 1
    return even, odd


# A.02 — Second Largest Distinct Element
# Question: Find the second largest distinct value in one pass, not using sorting. Return -1 if no such value exists.
# Time: O(n) | Space: O(1)
# Example: second_largest([12, 35, 1, 10, 34, 39]) -> 35
# Example: second_largest([50, 50]) -> -1
# Example: second_largest([-3, -9, -5]) -> -5

def second_largest(nums):
    first = float('-inf')
    second = float('-inf')
    for num in nums:
        if num > first:
            second = first
            first = num
        elif second < num < first:
            second = num
    if second == float('-inf'):
        return -1
    return second


# A.03 — Count Two-Digit Integers
# Question: Count integers whose absolute value is between 10 and 99 inclusive. Three-digit numbers must not count.
# Time: O(n) | Space: O(1)
# Example: count_two_digits([-10, -99, -10, -99, -1, -7, 5]) -> 4
# Example: count_two_digits([8, 10, 99, 100, -100]) -> 2

def count_two_digits(nums):
    count = 0
    for num in nums:
        if 10 <= abs(num) <= 99:
            count += 1
    return count


# A.04 — Positive Count Minus Negative Count
# Question: Return the count of strictly positive elements minus the count of strictly negative elements. Zero is neither.
# Time: O(n) | Space: O(1)
# Example: count_difference([-1, -2, -3, 5]) -> -2
# Example: count_difference([0, 1, -1]) -> 0

def count_difference(nums):
    positive = 0
    negative = 0
    for num in nums:
        if num > 0:
            positive += 1
        elif num < 0:
            negative += 1
    return positive - negative


# A.05 — Count Values Greater Than First Element
# Question: Count elements strictly greater than the first element; return 0 if empty.
# Time: O(n) | Space: O(1)
# Example: count_greater_than_first([4, 7, 2, 9, 4, 12]) -> 3
# Example: count_greater_than_first([]) -> 0

def count_greater_than_first(nums):
    if not nums:
        return 0
    first = nums[0]
    count = 0
    for num in nums:
        if num > first:
            count += 1
    return count


# A.06 — Sum Negative Elements
# Question: Sum all strictly negative numbers in the list.
# Time: O(n) | Space: O(1)
# Example: sum_negative([-5, 3, -2, 0, 8, -4]) -> -11

def sum_negative(nums):
    total = 0
    for num in nums:
        if num < 0:
            total += num
    return total


# A.07 — Sum Elements Outside Inclusive Range
# Question: Sum values strictly below low or strictly above high. Assume low <= high.
# Time: O(n) | Space: O(1)
# Example: sum_outside_range([2, 5, 8, 10, 15, 20], 5, 15) -> 22

def sum_outside_range(nums, low, high):
    total = 0
    for num in nums:
        if num < low or num > high:
            total += num
    return total


# A.08 — Sum Even Numbers Greater Than Target
# Question: Sum even values strictly greater than target.
# Time: O(n) | Space: O(1)
# Example: sum_even_greater([2, 4, 6, 8, 9, 10], 5) -> 24

def sum_even_greater(nums, target):
    total = 0
    for num in nums:
        if num % 2 == 0 and num > target:
            total += num
    return total


# A.09 — Sum Elements Smaller Than Last
# Question: Sum all elements strictly below the original last element. Return 0 if empty.
# Time: O(n) | Space: O(1)
# Example: sum_smaller_than_last([4, 8, 2, 10, 6]) -> 6
# Example: sum_smaller_than_last([]) -> 0

def sum_smaller_than_last(nums):
    if not nums:
        return 0
    last = nums[-1]
    total = 0
    for num in nums:
        if num < last:
            total += num
    return total


# A.10 — Count Elements Equal to First or Last
# Question: Count every element equal to the first or last value, counting each position only once. Empty input returns 0.
# Time: O(n) | Space: O(1)
# Example: count_first_or_last([2, 5, 2, 8, 7, 7]) -> 4
# Example: count_first_or_last([5, 5]) -> 2

def count_first_or_last(nums):
    if not nums:
        return 0
    first = nums[0]
    last = nums[-1]
    count = 0
    for num in nums:
        if num == first or num == last:
            count += 1
    return count


# A.11 — Find Largest Element
# Question: Return largest integer without max(). For this reference, return None for an empty array.
# Time: O(n) | Space: O(1)
# Example: find_largest([12, 5, 28, 9, 16]) -> 28
# Example: find_largest([]) -> None

def find_largest(nums):
    if not nums:
        return None
    largest = nums[0]
    for num in nums:
        if num > largest:
            largest = num
    return largest


# A.12 — Find Smallest Element
# Question: Return smallest integer without min(). For this reference, return None for an empty array.
# Time: O(n) | Space: O(1)
# Example: find_smallest([12, 5, 28, 9, 16]) -> 5
# Example: find_smallest([]) -> None

def find_smallest(nums):
    if not nums:
        return None
    smallest = nums[0]
    for num in nums:
        if num < smallest:
            smallest = num
    return smallest


# A.13 — Difference Between Largest and Smallest Element
# Question: Return largest minus smallest in one scan. For the empty input, this reference returns 0.
# Time: O(n) | Space: O(1)
# Example: find_difference([12, 5, 28, 9, 16]) -> 23
# Example: find_difference([2, 4, 6]) -> 4
# Example: find_difference([]) -> 0

def find_difference(nums):
    if not nums:
        return 0
    largest = nums[0]
    smallest = nums[0]
    for num in nums:
        if num > largest:
            largest = num
        if num < smallest:
            smallest = num
    return largest - smallest


# A.14 — Find Largest Even Element
# Question: Return the largest even value, or -1 if no even value exists.
# Time: O(n) | Space: O(1)
# Example: largest_even([3, 8, 12, 15, 6]) -> 12
# Example: largest_even([3, 5, 7, 9]) -> -1

def largest_even(nums):
    largest = float('-inf')
    for num in nums:
        if num % 2 == 0 and num > largest:
            largest = num
    if largest == float('-inf'):
        return -1
    return largest


# A.15 — Find Smallest Odd Element
# Question: Return the smallest odd value, or -1 if no odd value exists.
# Time: O(n) | Space: O(1)
# Example: smallest_odd([8, 5, 7, 3]) -> 3
# Example: smallest_odd([2, 4, 6, 8]) -> -1

def smallest_odd(nums):
    smallest = float('inf')
    for num in nums:
        if num % 2 != 0 and num < smallest:
            smallest = num
    if smallest == float('inf'):
        return -1
    return smallest


# A.16 — Sum Between Extremes
# Question: Find min and max, then sum values strictly between them, excluding all occurrences of both extremes. Empty input returns 0.
# Time: O(n) | Space: O(1)
# Example: sum_between_extremes([4, 8, 2, 10, 6]) -> 18
# Example: sum_between_extremes([7, 7]) -> 0
# Example: sum_between_extremes([]) -> 0

def sum_between_extremes(nums):
    if not nums:
        return 0
    largest = nums[0]
    smallest = nums[0]
    for num in nums:
        if num > largest:
            largest = num
        if num < smallest:
            smallest = num
    total = 0
    for num in nums:
        if smallest < num < largest:
            total += num
    return total


# A.17 — Largest Element Below the Average (Earlier Skipped Prompt)
# Question: Reconstructed revision: return the largest element strictly below the array's average, or None if none exists. This was not logged as independently solved.
# Time: O(n) | Space: O(1)
# Example: largest_below_average([2, 4, 6, 8, 10]) -> 4
# Example: largest_below_average([7, 7]) -> None
# Example: largest_below_average([]) -> None

def largest_below_average(nums):
    if not nums:
        return None
    total = 0
    for num in nums:
        total += num
    average = total / len(nums)
    largest = None
    for num in nums:
        if num < average:
            if largest is None or num > largest:
                largest = num
    return largest


# ============================================================================
# PENDING DAY 6 EXERCISE — Reference provided for later self-practice, not counted as independently solved
# ============================================================================

# P.01 — Longest Run of Equal Elements
# Question: Return the length of the longest consecutive group of equal elements. Empty array returns 0. Traverse once, without sorting or extra lists.
# Time: O(n) | Space: O(1)
# Example: longest_equal_run([1, 1, 2, 2, 2, 3]) -> 3
# Example: longest_equal_run([1, 2, 3]) -> 1
# Example: longest_equal_run([1, 1, 2, 1, 1]) -> 2
# Example: longest_equal_run([]) -> 0

def longest_equal_run(nums):
    if not nums:
        return 0
    current = 1
    best = 1
    for i in range(1, len(nums)):
        if nums[i] == nums[i - 1]:
            current += 1
        else:
            current = 1
        if current > best:
            best = current
    return best


# =============================================================================
# DEMO — edit or add the function call you want to run.
# =============================================================================

if __name__ == "__main__":
    print("Foundation revision reference — 91 entries")
    print("Second largest:", second_largest([12, 35, 1, 10, 34, 39]))
    print("Sum of digits:", sum_digits(507))
    print("First unique character:", first_unique_char("loveleetcode"))
