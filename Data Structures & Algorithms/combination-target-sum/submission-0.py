class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        result = []
        n = len(nums)
        if (n <= 0):
            return result

        def cal_comb_sums(arr, i, slate, curr_val):
            
            if (curr_val == target):
                result.append(slate[:])
                return

            if curr_val > target or i == n:
                return

            slate.append(arr[i])
            cal_comb_sums(arr, i, slate, curr_val+arr[i])
            slate.pop()
            cal_comb_sums(arr, i+1, slate, curr_val)

            return


        cal_comb_sums(nums, 0, [], 0)

        return result
        