class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        count = 0
        n = len(s)
        m = len(t)
        memo = {}

        def countWays(start, movingIdx, strLen):

            if m == strLen:
                return 1

            if movingIdx >= n or m - strLen > n - strLen:
                return 0

            if (start, movingIdx) in memo:
                return memo[(start, movingIdx)]

            take = 0
            if t[start] == s[movingIdx]:
                take = countWays(start+1, movingIdx+1, strLen + 1)
            skip = countWays(start, movingIdx+1, strLen)

            memo[(start, movingIdx)] = take + skip
            return memo[(start, movingIdx)]

        return countWays(0, 0, 0)
        