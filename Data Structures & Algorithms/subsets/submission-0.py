class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        if len(nums) <= 0:
            return []

        result = []
        n = len(nums)

        def subsets(arr, i, slate):

            if i == n:
                # print(i, slate)
                result.append(slate[:])
                return

            subsets(arr, i+1, slate)
            slate.append(arr[i])
            subsets(arr, i+1, slate)
            slate.pop()

        subsets(nums, 0, [])

        return result