class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        count_sum = 0
        min_length = float('inf')
        left = 0

        for right in range(len(nums)):
            count_sum += nums[right]

            while count_sum >= target:
                min_length = min(min_length, right - left + 1)
                count_sum -= nums[left]
                left += 1
        return min_length if min_length != float('inf') else 0