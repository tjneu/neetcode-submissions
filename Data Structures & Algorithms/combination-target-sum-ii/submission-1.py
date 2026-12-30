class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        

        candidates.sort()
        result = []
        n = len(candidates)

        def sum_helper(i, slate, sum_so_far):
            # print(i)
            if sum_so_far == target:
                result.append(slate[:])
                return

            if i == n or sum_so_far > target:
                return

            slate.append(candidates[i])
            sum_helper(i+1, slate, sum_so_far+candidates[i])
            slate.pop()

            j = i
            while j < n and candidates[j] == candidates[i]:
                j += 1
            sum_helper(j, slate, sum_so_far)
            

        sum_helper(0, [], 0)
        return result