class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        mapping={}

        for i in nums:
            mapping[i]= mapping.get(i,0)+1

            if mapping[i]>1:
               return True
        return False

        