from heapq import heappush, heappop

class Solution:
    # heap approach
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1

        heap = [] # we start with an empty heap, so heapify is NOT needed
        for key, val in count.items():
            heapq.heappush(heap, (val, key)) # ordered val first
            if len(heap) > k:
                heapq.heappop(heap)
        
        return [key for val, key in heap]
