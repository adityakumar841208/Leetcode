class Solution:
    def smallestPalindrome(self, s: str) -> str:
        
        n = len(s)

        if n == 1:
            return s

        half = n // 2
        sortedStr = sorted(s[:half])
        if n % 2 == 0:
            middle = []
        else:
            middle = [s[half]]


        return "".join(sortedStr + middle + sortedStr[::-1])
