# Day 1: Arrays

## What an array really is
- Ordered collection of elements in memory
- Access by index → O(1)
- Scanning all elements once → O(n)
- Nested scans → 🚨 O(n²) 🚨

Mental model:
- Jumping to a position is instant
- Checking everything takes time

---

## Time Complexity Basics
- O(1): constant time (index access)
- O(n): linear time (single loop)
- O(n²): nested loops (danger zone)

Rule of thumb:
If you loop inside a loop over the same array, question your life choices.

---

## The Accumulator Pattern (Core Day 1 Pattern)
Used when:
- You only need ONE value
- Order does NOT matter

Examples:
- Max / Min
- Sum
- Count
- Best / Worst score

❌ Bad ideas:
- Sorting first
- Using built-ins without understanding
- Returning inside the loop
- Initializing max to 0 (breaks negatives)

✅ Correct approach:
- Store a running value (accumulator)
- Initialize it to the first element
- Loop once
- Update when a better value is found
- Return AFTER the loop

```python
def find_max(nums):
    max_val = nums[0]
    for num in nums[1:]:
        if num > max_val:
            max_val = num
    return max_val
```
- Time: O(n)
- Space: O(1)

## When should you sort an array?

Sorting is justified **ONLY** when order matters.

### Sort when:

1. You need relative order

- Median

- Percentiles

- k-th smallest / largest

2. The problem explicitly asks for order

- "Return the array in sorted order"

- "Merge intervals"

- "Two pointers on a sorted array"

3. Sorting enables a better solution

- O(n²) → O(n log n)

- Two pointers after sorting

## When sorting is a bad idea

- When you only need a single value

- When order is irrelevant

- When a one-pass solution exists

Sorting adds **O(n log n)** cost even when unnecessary.

# Day 2: Two Pointers vs Sliding Window