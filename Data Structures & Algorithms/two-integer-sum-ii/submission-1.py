class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        freq = {} 
        n = len(numbers)

        for i in range(n):
            needed = target - numbers[i]
            if needed in freq:
                return [freq[needed] + 1,i+1]
            else:
                freq[numbers[i]] = i
        