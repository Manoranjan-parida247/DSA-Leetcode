class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        # x =len(nums) // 2
        count = 0
        el = -1
        
        for num in nums:
            if count == 0:
                count += 1
                el = num
            elif el == num:
                count += 1
            else:
                count -= 1
        return el
        