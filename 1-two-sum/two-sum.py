class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        map = {} #{nums[i], i}

        for i in range(len(nums)):
            remain = target - nums[i]
            if remain in map:
                return [i, map[remain]]
            else:
                map[nums[i]] = i
        
        return None