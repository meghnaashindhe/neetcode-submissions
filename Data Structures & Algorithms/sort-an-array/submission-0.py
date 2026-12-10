class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        n = 0
        for _ in nums:
            n += 1

        def sift_down(parent: int, size: int) -> None:
            while 2 * parent + 1 < size:
                child = 2 * parent + 1
                right = child + 1

                if right < size and nums[right] > nums[child]:
                    child = right

                if nums[parent] >= nums[child]:
                    return

                nums[parent], nums[child] = nums[child], nums[parent]
                parent = child

        # Build the max heap from the last parent up to the root.
        parent = n // 2 - 1
        while parent >= 0:
            sift_down(parent, n)
            parent -= 1

        # Move the largest remaining value into its final slot.
        end = n - 1
        while end > 0:
            nums[0], nums[end] = nums[end], nums[0]
            sift_down(0, end)
            end -= 1

        return nums