class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count = 0
        for i in nums:
            count = 1 + count
        in_list = set(nums)
        if len(in_list) == count:
            return False
        else: 
            return True