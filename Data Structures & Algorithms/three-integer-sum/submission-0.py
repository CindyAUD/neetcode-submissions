class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            target = -nums[i]
            pairs = []

            self.two_sum_two_pointers(nums, i + 1, target, pairs)
            for pair in pairs:
                result.append([nums[i]] + pair)
        return result
    def two_sum_two_pointers(self, nums: list[int], start_idx: int, target: int, pairs: list[list[int]]):
        left = start_idx
        right = len(nums) - 1

        while left< right:
            current_sum = nums[left] + nums[right]
            if current_sum == target:
                pairs.append([nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left-1]:
                    left += 1
                while left < right and nums[right] == nums[right+1]:
                    right -= 1
            elif current_sum < target:
                left += 1
            else:
                right -= 1
        return []
        
        