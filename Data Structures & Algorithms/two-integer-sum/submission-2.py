class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        a = {}

        for en,i in enumerate(nums):
            res = target - i
            if res in a:
                return [a[res], en]
            a[i] = en
