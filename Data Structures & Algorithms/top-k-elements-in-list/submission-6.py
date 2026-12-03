from heapq import heappush, heappop

class Solution:
    # heap approach
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1

        heap = [] # we start with an empty heap, so heapify is NOT needed
        for key, val in count.items():
            heappush(heap, (val, key)) # ordered val first
            if len(heap) > k:
                heappop(heap)
        
        return [key for val, key in heap]
    
    # bucket approach
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1

        bucket = [[] for _ in range(len(nums) + 1)] 
        for key, val in count.items():
            bucket[val].append(key)

        res = []
        # iterate over bucket, not num
        for i in range(len(bucket)-1, -1, -1):
            for item in bucket[i]:
                if k == 0:
                    return res
                res.append(item)
                k -= 1
        return res

