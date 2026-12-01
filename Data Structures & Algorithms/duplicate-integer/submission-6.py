class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s = set()
        for i in range(len(nums)):
            if nums[i] in s: #checking membership
                return True
            s.add(nums[i]) #adding to the set if the element does not exist yet
        return False
        

        