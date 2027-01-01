class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
       h_map = {} 
       n_list = [] 

       for i in nums:
            h_map[i] = 1 + h_map.get(i,0)
        
       sorted_map = dict(sorted(h_map.items(),key=lambda item:item[1],reverse=True))

       n_list.extend(list(sorted_map.keys())[:k])
       return n_list