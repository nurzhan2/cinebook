class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        l = len(nums)
        count = 0
        for i in range(l):
            min = nums[i]
            max = min
            for j in range(i + 1, l):
                if nums[j] > max:
                    max = nums[j]
                if nums[j] < min:
                    min = nums[j]
                count += max - min

        return count
