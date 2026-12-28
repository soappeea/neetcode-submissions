class Solution:
    def canJump(self, nums: List[int]) -> bool:
        goal = len(nums) - 1 # start from end. rep the leftmost index that we must be able to reach
        for i in range(len(nums) - 2, -1, -1):
            if nums[i] + i >= goal:
                goal = i
            
        return goal == 0