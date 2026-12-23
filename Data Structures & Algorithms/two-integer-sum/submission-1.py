class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dct = {}

        for idx, num in enumerate(nums):
            complement = target - num
            if complement in dct:
                return [dct[complement], idx]
            dct[num] = idx

        return []