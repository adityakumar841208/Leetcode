class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        
        n = len(nums)
        res = 0

        for i in range(n):
            n1 = nums[i]
            n2 = nums[i]
            for j in range(i + 1, n):
                n1 = min(n1, nums[j])
                n2 = max(n2, nums[j])
                res += n2 - n1
    

        return res

solution = Solution()

print(solution.subArrayRanges([1, 2, 3]))