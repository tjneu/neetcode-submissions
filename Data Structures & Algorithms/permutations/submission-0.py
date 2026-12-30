class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        result = []
        n = len(nums)
        if n <= 0:
            return result
            

        def get_perms(i, slate):
            if i == n:
                result.append(slate[:])

            for j in range(i, n):
                slate[i], slate[j] = slate[j], slate[i]
                get_perms(i+1, slate)
                slate[i], slate[j] = slate[j], slate[i]

        get_perms(0, nums[:])
        print(result)
        return result