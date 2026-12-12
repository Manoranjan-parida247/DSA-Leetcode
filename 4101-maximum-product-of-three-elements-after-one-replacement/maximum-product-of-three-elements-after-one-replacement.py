
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_element = 0
        second_max_element = 0

        for num in nums:
            num = abs(num)

            if num > max_element:
                second_max_element = max_element
                max_element = num

            elif num > second_max_element:
                second_max_element = num

        return max_element * second_max_element * (10**5)
