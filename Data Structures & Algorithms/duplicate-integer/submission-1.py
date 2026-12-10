class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hS=set()

        for value in nums:
            if value in hS:
                return True
            hS.add(value)
            
        return False

        