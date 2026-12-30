class Solution:
    def rob(self, nums: List[int]) -> int:
        
        n = len(nums)

        if n < 2:
            return nums[n-1]

        money = [0] * n
        money[0] = nums[0]

        for i in range(1, n-1):
            money[i] = max(money[i-1], money[i-2] + nums[i])

        ans1 = money[n-2]

        money = [0] * n
        money[1] = nums[1]

        for i in range(2, n):
            money[i] = max(money[i-1], money[i-2] + nums[i])

        return max(ans1, money[n-1])