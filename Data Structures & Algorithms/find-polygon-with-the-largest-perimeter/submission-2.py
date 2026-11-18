class Solution:
    def largestPerimeter(self, nums: List[int]) -> int:
        nums.sort()

        running = 0

        m = 0

        for i in nums:
            if running > i:
                m = running + i
            running += i
        if m == 0:
            return -1
        return m

