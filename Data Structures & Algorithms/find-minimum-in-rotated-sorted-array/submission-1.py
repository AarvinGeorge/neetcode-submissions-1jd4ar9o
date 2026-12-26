#Intuitve optimized : Findining minimum in rotated sorted array we find min by dividing the array looking at halfs that are not sorted
#Time complexity :  O(logn) because keeps getting divided in half till we find the array
#Space comlexity : O(1)
class Solution:
    def findMin(self, nums: List[int]) -> int:
        res = nums[0]
        l, r = 0, len(nums) - 1

        while l <= r:
            if nums[l] < nums[r]:
                res = min(res,nums[l])
                break
            
            m = (l+r) // 2
            res = min(res, nums[m])
            if nums[m] >= nums[l]:
                l = m + 1
            else:
                r = m - 1
            
        return res