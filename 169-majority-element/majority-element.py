class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count = 0
        elem = None

        for num in nums:
            if count == 0:
                count += 1
                elem = num
            elif elem == num:
                count += 1
            else:
                count -= 1
        return elem