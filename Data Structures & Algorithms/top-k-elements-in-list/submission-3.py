from collections import Counter
from itertools import chain, islice

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        if not nums or k <= 0: return []

        counts = Counter(nums)
        if k == len(counts):
            return list(counts.keys())
        
        max_freq = max(counts.values())
        buckets = [[] for _ in range(max_freq + 1)]
        for num, freq in counts.items():
            buckets[freq].append(num)
        
        return list(
            islice(
                chain.from_iterable(
                    reversed(buckets)
                ), k
            )
        )
