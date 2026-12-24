class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        result = []
        subset = []

        candidates.sort()
        
        def dfs(start):
            if sum(subset) == target:
                result.append(subset.copy())
            if sum(subset) > target:
                return 
            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i-1]:
                    continue 
                subset.append(candidates[i])
                dfs(i+1)
                subset.pop()
        dfs(0)
        return result
                
                
        