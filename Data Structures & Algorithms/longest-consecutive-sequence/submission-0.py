class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        numbers = set(nums)
        longest = 0

        for num in numbers:
            if num - 1 in numbers:
                continue  # Skip to the next number in the for loop

            length = 1  # Count the starting number itself
            while num + length in numbers:
                length += 1

            longest = max(longest, length)

        return longest