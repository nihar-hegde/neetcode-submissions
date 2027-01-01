class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        freq = {}
        for i,n in enumerate(nums):
            needed = target - n
            if needed in freq:
                return [freq[needed],i]
            else:
                freq[n] = i 