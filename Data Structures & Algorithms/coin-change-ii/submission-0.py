class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        #i = amount, dp[i] = # of combinations
        dp = [0] * (amount + 1)
        #there is 1 way to make 0 (choose no coins at all)
        dp[0] = 1

        for i in range(len(coins)):
            for a in range(1, amount + 1):
                #if you spend on coins[i] coin toward amount a, you still need a - coins[i]
                dp[a] += dp[a - coins[i]] if coins[i] <= a else 0
        
        return dp[amount]