class Solution:
    def stoneGame(self, piles):
        n = len(piles)
        bob = sum(piles)
        dp = [[-1] * n for i in range(n)]

        def solve(start, end):
            if start > end:
                return 0

            if start == end:
                return piles[start]

            if dp[start][end] != -1:
                return dp[start][end]

            take_i = piles[start] + min(solve(start+1 , end-1), solve(start+2, end))
            take_j = piles[end] + min(solve(start, end-2), solve(start+1, end-1))
            dp[start][end] = max(take_i, take_j)

            return dp[start][end]
        
        alice = solve(0, n-1)

        return alice > bob - alice

solution = Solution()
print(solution.stoneGame([1,4,10,8,3,2,4,1]))