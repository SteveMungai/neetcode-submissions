from typing import List

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        nums.sort()                      # sorting lets the two pointers work
        result = []                      # NEW: collects every triplet found

        for i in range(n - 2):           # i is the fixed first element
            if i > 0 and nums[i] == nums[i - 1]:
                continue                 # NEW: skip duplicate first numbers

            left = i + 1                 # start of the remaining array
            right = n - 1                # FIXED: last valid index, not n+1

            requiredSum = -nums[i]       # FIXED: other two must add up to -nums[i]

            while left < right:
                current = nums[left] + nums[right]

                if current == requiredSum:
                    result.append([nums[i], nums[left], nums[right]])  # save it
                    left += 1            # NEW: move both pointers inward
                    right -= 1
                    # NEW: skip duplicates so triplets stay unique
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
                elif current < requiredSum:
                    left += 1            # sum too small, need a bigger number
                else:
                    right -= 1           # sum too big, need a smaller number

        return result                    # FIXED: return the list, not True/False