class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        counts = {}
        halfway = len(nums) // 2

        for num in nums:
            counts[num] = counts.get(num, 0) + 1

            if counts[num] > halfway:
                return num