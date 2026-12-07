class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # generate freq map O(n)

        freq_map = dict()
        for num in nums:
            if num in freq_map:
                freq_map[num] += 1
            else:
                freq_map[num] = 1
        
        heap = []
        # add each to a min heap (max size is k) 
        for key, value in freq_map.items():
            heapq.heappush(heap, (value, key)) # nlogk
            if len(heap) > k:  
                heapq.heappop(heap)  #nlogk
        
        # O(n)
        result = []
        for freq, num in heap:
            result.append(num)

        return result
        
        


