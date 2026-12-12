# Longest Common Prefix

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Write a function to find the longest common prefix string amongst an array of strings.

If there is no common prefix, return an empty string `""`.

 

Original
Python3
 **Example 1:** 

```
Input: strs = ["flower","flow","flight"]
Output: "fl"

```

 **Example 2:** 

```
Input: strs = ["dog","racecar","car"]
Output: ""
Explanation: There is no common prefix among the input strings.

```

 

 **Constraints:** 

- 1 <= strs.length <= 200
- 0 <= strs[i].length <= 200
- strs[i] consists of only lowercase English letters if it is non-empty.

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.2 MB (beats 32.60%)  
**Submitted:** 2026-12-12T13:32:23.401Z  

```py
class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if len(strs)==0:
            return""
        result=""
        base=strs[0]
        for i in range(0,len(base)):
            for word in strs[1:]:
                if i==len(word) or base[i]!=word[i]:
                    return result
            result+=base[i]
        return result
        
        
        
```

---

[View on LeetCode](https://leetcode.com/problems/longest-common-prefix/)