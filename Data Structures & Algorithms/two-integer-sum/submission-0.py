class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for index in range(0, len(nums)):
            num = nums[index]
            difference = target - num
            if difference in seen:
                return [seen[difference], index]
            seen[num] = index
        return []
        