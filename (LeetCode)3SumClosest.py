class Solution(object):

    def threeSumClosest(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        # 1. Sort the array to enable two-pointer strategy
        nums.sort()

        # Initialize closest_sum with the sum of the first three numbers
        closest_sum = nums[0] + nums[1] + nums[2]

        # 2. Iterate through each element as the first element of the triplet
        for i in range(len(nums) - 2):
            left = i + 1
            right = len(nums) - 1

            # 3. Two-pointer search for the remaining two elements
            while left < right:
                current_sum = nums[i] + nums[left] + nums[right]

                # Exact match found! No sum can be closer than target itself
                if current_sum == target:
                    return current_sum

                # Update closest_sum if current_sum is closer to target
                if abs(target - current_sum) < abs(target - closest_sum):
                    closest_sum = current_sum

                # Adjust pointers based on comparison
                if current_sum < target:
                    left += 1  # Need a larger sum -> move left pointer right
                else:
                    right -= 1  # Need a smaller sum -> move right pointer left

        return closest_sum
