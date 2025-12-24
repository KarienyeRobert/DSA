#1️⃣ Accumulator Pattern
# The 'Find max' problem
# ❌ bad ideas:
# Sorting first, using built-ins without understanding, returning inside the loop,
# initializing max to 0 (breaks negatives)
# ✅ Correct approach (Accumulator pattern):
# Store a running value, initialize it to the first element.
# Loop once, update when you find something better, return after the loop.

def find_max(nums):
    max_val = nums[0]
    for num in nums[1:]:
        if num > max_val:
            max_val = num
    return max_val


#2️⃣ Sorting Pattern (when order matters)
# The 'Find median' problem
# ❌ bad ideas:
# Assuming array is already ordered, ignoring even-length case
# ✅ Correct approach:
# Sort the array, then pick the middle element(s)
def find_median(nums):
    nums.sort()
    n=len(nums)
    mid = n//2

    if n % 2 == 1:
        return nums[mid]
    else:
        return (nums[mid] + nums[n//2 - 1])/2


#3️⃣ Two Pointers Pattern (sorting enables this)
# The 'Two sum (sorted)' problem
# ❌ bad ideas:
# Nested loops → O(n²)
# ✅ Correct approach:
# Sort array, use two pointers moving inward
def two_sum_sorted(nums,target):
    nums.sort()
    left,right=0, len(nums)-1

    while left<right:
        s=nums[left]+nums[right]
        if s == target:
            return True
        elif s<target:
            left+=1
        else:
            right-=1

    return False