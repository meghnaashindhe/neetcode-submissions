class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        counts = {0: 1}
        running_sum = 0
        answer = 0

        for num in nums:
            running_sum += num

            needed = running_sum - k
            answer += counts.get(needed, 0)

            counts[running_sum] = counts.get(running_sum, 0) + 1

        return answer
        