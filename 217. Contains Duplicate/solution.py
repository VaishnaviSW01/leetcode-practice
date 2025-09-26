class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        return len(nums)!=len(set(nums))
        if containsDuplicate(nums):
            print(true)
        else:
            print(false)