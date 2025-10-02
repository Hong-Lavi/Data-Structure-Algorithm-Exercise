# 1. Find Insert Position in Sorted Array

# Given a sorted array of distinct integers and a target value, write a function `searchInsert(nums, target)` that returns the index if the target is found.
# If not, return the index where it would be if it were inserted in order.

# ### Requirements
# *   `nums` contains distinct values sorted in ascending order.
# *   *** The search algorithm must have O(log n) runtime complexity. ***


def searchInsert(nums, target):
    left, right = 0, len(nums) - 1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return left