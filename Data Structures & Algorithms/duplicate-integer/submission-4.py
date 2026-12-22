class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        a = list(set(nums))
        if len(nums)==len(a):
            return False
        return True
