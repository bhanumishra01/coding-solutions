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
            