class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pairs = sorted((num, i) for i, num in enumerate(nums))

        left, right = 0, len(pairs) - 1

        while left < right:
            current = pairs[left][0] + pairs[right][0]

            if current == target:
                
                return sorted([pairs[left][1], pairs[right][1]])
            elif current < target:
                left += 1
            else:
                right -= 1