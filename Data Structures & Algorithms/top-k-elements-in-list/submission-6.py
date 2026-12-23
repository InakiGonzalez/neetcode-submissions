import heapq
from collections import Counter

class Pair:
    def __init__(self, val, freq):
        self.val = val
        self.freq = freq
        
    def __lt__(self,other):
        return self.freq > other.freq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        heap = [Pair(num,freq) for num, freq in counts.items()]
        heapq.heapify(heap)
        return [heapq.heappop(heap).val for _ in range(k)]
