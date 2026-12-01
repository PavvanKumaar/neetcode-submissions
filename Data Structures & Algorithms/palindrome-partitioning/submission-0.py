class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def checkPalindrome(s):
            if s == s[::-1]:
                return True
            return False
        current = []
        result = []
        def backtrack(start):
            if start == len(s):
                result.append(current.copy())
                return
            for i in range(start+1,len(s)+1):
                subs = s[start:i]
                if checkPalindrome(subs):
                    current.append(subs)
                    backtrack(i)
                    current.pop()
        backtrack(0)        
        return result