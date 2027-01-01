class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        if amount == 0:
            return 0
        num_coins = [999999] * (amount+1)
        num_coins[0] = 0

        coins.sort()

        for i in range(1, amount+1):
            for coin in coins:
                if coin <= i:
                    num_coins[i] = min(num_coins[i], 1 + num_coins[i-coin])
                    
        return -1 if num_coins[-1] >= 999999 else num_coins[-1]