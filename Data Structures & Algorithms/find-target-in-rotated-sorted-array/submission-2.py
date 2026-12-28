#find target in a rotated array. The intuition is that we find the lowest value which is the pivot of the rotation and from there first look for the target using a binary search function in the subset before the pivot and then after the pivot (pivot included)

#time complexity :  O(logn)
#space complexity :  O(1)

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l < r:
            m = (l+r) // 2
            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m 
        pivot = l

        def binary_search(left: int, right: int) -> int:
            while left <= right:
                mid = (left + right) // 2
                if nums[mid] == target:
                    return mid
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            return -1
        
        result = binary_search(0, pivot - 1)

        return result if result != -1 else binary_search(pivot, len(nums) - 1)