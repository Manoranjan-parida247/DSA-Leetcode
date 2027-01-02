
class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:

        n = len(nums)
        ans = []

        # Sort the given array
        nums.sort()

        # Find quadruplets
        for i in range(n):

            # Skip duplicates for i
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            for j in range(i + 1, n):

                # Skip duplicates for j
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue

                # Two pointers
                k = j + 1
                l = n - 1

                while k < l:

                    total = nums[i] + nums[j] + nums[k] + nums[l]

                    if total == target:

                        ans.append([
                            nums[i],
                            nums[j],
                            nums[k],
                            nums[l]
                        ])

                        k += 1
                        l -= 1

                        # Skip duplicates
                        while k < l and nums[k] == nums[k - 1]:
                            k += 1

                        while k < l and nums[l] == nums[l + 1]:
                            l -= 1

                    elif total < target:
                        k += 1

                    else:
                        l -= 1

        return ans
