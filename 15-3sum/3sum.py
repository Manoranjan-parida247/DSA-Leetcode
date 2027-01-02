
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        ans = []
        n = len(nums)

        # Sort the input array
        nums.sort()

        for i in range(n):

            # Skip duplicate elements
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            # Two pointers
            j = i + 1
            k = n - 1

            while j < k:

                total = nums[i] + nums[j] + nums[k]

                if total < 0:
                    j += 1

                elif total > 0:
                    k -= 1

                else:
                    # Found a triplet
                    ans.append([nums[i], nums[j], nums[k]])

                    # Move both pointers
                    j += 1
                    k -= 1

                    # Skip duplicates
                    while j < k and nums[j] == nums[j - 1]:
                        j += 1

                    while j < k and nums[k] == nums[k + 1]:
                        k -= 1

        return ans
