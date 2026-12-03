class Solution:
    def numDecodings(self, s: str) -> int:
        if s[0] == "0":
            return 0
        if len(s) == 1:
            return 1

        dp = [0] * len(s)
        dp[0] = 1

        for i in range(1, len(s)):
            
            # 0 then we must combine with previous if previous is not 1 or 2 then like we are cooked
            if s[i] != "0":
                dp[i] += dp[i-1]
            
            if 10 <= int(s[i-1 : i+1]) <= 26:
                if i >= 2:
                    dp[i] += dp[i-2]
                
                else:
                    dp[i] += 1
        
        return dp[-1]