from collections import defaultdict
from typing import List

class Solution:

    _ALPHABET_SIZE = 26
    _ASCII_LOWERCASE_A = ord('a')

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        anagram_groups: defaultdict[tuple[int, ...], list[str]] = defaultdict(list)
        for word in strs:
            frequency_key = self._build_frequency_key(word)
            anagram_groups[frequency_key].append(word)
        return list(anagram_groups.values())
    
    @classmethod
    def _build_frequency_key(cls, word: str) -> tuple[int, ...]:

        frequencies = [0] * cls._ALPHABET_SIZE
        for char in word:
            frequencies[ord(char) - cls._ASCII_LOWERCASE_A] += 1
        return tuple(frequencies)
