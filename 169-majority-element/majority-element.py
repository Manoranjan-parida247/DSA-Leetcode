class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        x =len(nums) // 2
        map = {}

        for num in nums:
            # if num not in map:
            #     map[num] = 1
            # else:
            #     map[num] = map.get(num) + 1
            map[num] = map.get(num, 0) + 1
            if map.get(num) > x:
                return num
        return None
        