class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        mappings = {"2":"abc","3":"def","4":"ghi","5":"jkl","6":"mno","7":"pqrs","8":"tuv","9":"wxyz"}
        current = []
        result = []
        alphabets = "abcdefghijklmnopqrstuvwxyz"
        def helper(start):
            if len(current) == len(digits):
                result.append(''.join(current))
                return
            digit = digits[start]

            for char in mappings[digit]:
                current.append(char)
                helper(start+1)
                current.pop()
        if len(digits) == 0:
            return []
        helper(0)
        return result