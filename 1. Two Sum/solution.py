class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        twoSum = {}
        for i,n in enumerate(nums):
            if target-n in twoSum:
                return (twoSum[target -n],i)
            twoSum[n]=i
        