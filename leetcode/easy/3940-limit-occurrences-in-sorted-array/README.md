# Limit Occurrences in Sorted Array

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given a  **sorted**  integer array `nums` and an integer `k`.

Return an array such that each  **distinct**  element appears  **at most**  `k` times, while preserving the relative order of the elements in `nums`.

Note: If a distinct element appears  **at least**  `k` times, then it must appear  **exactly**  `k` times in the resulting array.

 

Original
Python3
 **Example 1:** 

 **Input:**  nums = [1,1,1,2,2,3], k = 2

 **Output:**  [1,1,2,2,3]

 **Explanation:** 

Each element can appear at most 2 times.

- The element 1 appears 3 times, so only 2 occurrences are kept.
- The element 2 appears 2 times, so both occurrences are kept.
- The element 3 appears 1 time, so it is kept.

Thus, the resulting array is `[1, 1, 2, 2, 3]`.

 **Example 2:** 

 **Input:**  nums = [1,2,3], k = 1

 **Output:**  [1,2,3]

 **Explanation:** 

All elements are distinct and already appear at most once, so the array remains unchanged.

 

 **Constraints:** 

- 1 <= nums.length <= 100
- 1 <= nums[i] <= 100
- nums is sorted in non-decreasing order.
- 1 <= k <= nums.length

 

 **Follow-up:** 

- Can you solve this in-place using O(1) extra space?
- Note that the space used for returning or resizing the result does not count toward the space complexity mentioned above, as some languages do not support in-place resizing.

## Solution

**Language:** Python  
**Runtime:** 2 ms (beats 75.76%)  
**Memory:** 19.2 MB (beats 34.85%)  
**Submitted:** 2026-12-07T11:06:45.006Z  

```py
class Solution:
    def limitOccurrences(self, nums: list[int], k: int) -> list[int]:
        ans=[]
        count=1
        ans.append(nums[0])
        for i in range(1,len(nums)):
            if nums[i]==nums[i-1]:
                count+=1
            else:
                count=1
            if count<=k:
                ans.append(nums[i])
        return ans
            
```

---

[View on LeetCode](https://leetcode.com/problems/limit-occurrences-in-sorted-array/)