class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        passed_elements = set()
        for value in nums:
            if value in passed_elements:
                return True
            passed_elements.add(value)
        return False