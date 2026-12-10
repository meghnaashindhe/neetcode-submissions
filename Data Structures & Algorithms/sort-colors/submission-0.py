class Solution:
    def sortColors(self, nums: list[int]) -> None:
        counts = [0, 0, 0]

        for color in nums:
            counts[color] += 1

        write_index = 0

        for color in range(3):
            for _ in range(counts[color]):
                nums[write_index] = color
                write_index += 1