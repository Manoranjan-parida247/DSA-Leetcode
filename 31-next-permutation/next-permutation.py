
class Solution:
    def nextPermutation(self, nums: List[int]) -> None:

        n = len(nums)
        idx = -1

        # Step 1: Find the first decreasing element from the end
        for i in range(n - 2, -1, -1):
            if nums[i] < nums[i + 1]:
                idx = i
                break

        if idx == -1:
            # Already the last permutation
            self.reverse(nums, 0, n - 1)

        else:
            # Step 2: Find the next greater element to swap
            for i in range(n - 1, idx, -1):
                if nums[i] > nums[idx]:
                    nums[i], nums[idx] = nums[idx], nums[i]
                    break

            # Step 3: Reverse the suffix
            self.reverse(nums, idx + 1, n - 1)

    def reverse(self, nums, start, end):

        while start < end:
            nums[start], nums[end] = nums[end], nums[start]

            start += 1
            end -= 1
