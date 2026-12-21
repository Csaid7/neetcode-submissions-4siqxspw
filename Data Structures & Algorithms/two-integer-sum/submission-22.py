class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        set_ =  {}
        for i in range(len(nums)):
            diff = target - nums[i]
            if  diff in set_:
                return [ set_[diff], i]
            set_[nums[i]] = i

        