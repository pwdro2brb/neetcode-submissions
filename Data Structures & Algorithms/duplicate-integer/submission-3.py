class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        visto = set()
        for i in nums:
            if i in visto:
                return True
            visto.add(i)
        return False
