class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dp = [0]*(n+1)
        dp[0] = 1
        for i in range(1,n+1):
            for j in range(i):
                if s[j] == "0" or int(s[j:i])>26:
                    continue
                dp[i] += dp[j]
        return dp[-1]    