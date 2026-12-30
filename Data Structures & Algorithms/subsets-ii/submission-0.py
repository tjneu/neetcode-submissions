class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        
        nums.sort()
        n = len(nums)
        result = []

        if n == 0:
            return result


        def subsetsWithDupHelper(i, slate):

            if i == n:
                result.append(slate[:])
                # print(slate[:])
                return

            slate.append(nums[i])
            subsetsWithDupHelper(i+1, slate)
            slate.pop()

            j = i
            while j < n and nums[i] == nums[j]:
                j += 1
            subsetsWithDupHelper(j, slate)

            return


        subsetsWithDupHelper(0, [])
        # print(result)
        return result