import heapq
from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        heap = []
        for key,val in counts.items():
            item = [-val,key] 
            heap.append(tuple(item))
        heapq.heapify(heap)
        return [heapq.heappop(heap)[1] for _ in range(k)]