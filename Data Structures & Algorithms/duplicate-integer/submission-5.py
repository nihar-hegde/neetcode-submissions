class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # numbers = list(set(nums))
        # if len(numbers) == len(nums):
        #     return False
        # return True
        return len(set(nums))  != len(nums)