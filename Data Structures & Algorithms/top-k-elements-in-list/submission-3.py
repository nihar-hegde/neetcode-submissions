class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = {}
        for num in nums:
            if num in res:
                res[num] += 1
            else:
                res[num] = 1
        list_num = list(res.items())
        sorted_list=sorted(list_num, key=lambda item: item[1],reverse=True)
        first_k = sorted_list[:k]
        first_items = []
        for i in first_k:
            first_items.append(i[0])
        return first_items