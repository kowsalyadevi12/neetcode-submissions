class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        key={}
        for i in nums:
            if i in key:
                return True
            else:
                key[i]=1
        return False