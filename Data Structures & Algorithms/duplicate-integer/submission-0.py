class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        elemCount = {}
        for i in nums:
            if i in elemCount:
                return True
            else:
                elemCount[i] = 1
        return False


    