class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        def dfs(start, total, curr):
            if total == target:
                paths.append(curr.copy()) # lists are mutable
            
            for i in range(start, len(nums)):
                if total + nums[i] <= target:
                    curr.append(nums[i])
                    dfs(i, total + nums[i], curr)
                    curr.pop() # remove possibility
            
        paths = []
        dfs(0, 0, [])
        return paths