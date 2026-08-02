class Solution:
    def predictTheWinner(self, nums: list[int]) -> bool:
        n = len(nums)
        player2 = sum(nums)
        player1 = 0
        dp = [[-1] * n for i in range(n)]

        def Solve(start, end):

            if start > end:
                return 0

            if start == end:
                return nums[start]

            if dp[start][end] != -1:
                return dp[start][end]

            take_i = nums[start] + min(Solve(start+1, end-1), Solve(start+2, end))
            take_j = nums[end] + min(Solve(start+1, end-1), Solve(start, end-2))
            
            
            dp[start][end] = max(take_i, take_j)
            return dp[start][end]

        player1 = Solve(0, n-1)
        return player1 >= player2 - player1

solution = Solution()
print(solution.predictTheWinner([1,5,2]))