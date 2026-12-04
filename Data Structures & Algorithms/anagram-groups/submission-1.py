from collections import Counter, defaultdict
from typing import List

class Solution:

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        anagram_groups: defaultdict[frozenset[tuple[str, int]], list[str]] = (defaultdict(list))
        for word in strs:
            frequency_key = frozenset(Counter(word).items())
            anagram_groups[frequency_key].append(word)

        return list(anagram_groups.values())
