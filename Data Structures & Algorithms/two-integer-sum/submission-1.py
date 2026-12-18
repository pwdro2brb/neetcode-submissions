class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        a = {}

        for indx, i in enumerate(nums):
            sub = target - i
            if sub in a:
                return [a[sub], indx ]
            a[i] = indx