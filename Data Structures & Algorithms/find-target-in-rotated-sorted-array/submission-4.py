class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        l, r = 0, len(nums)-1

        if l == r:
            if target == nums[l]:
                return 0
            else:
                return -1

        while l <= r:

            mid = (l+r) // 2

            print(l, mid, r)
            if target == nums[mid]:
                return mid

            if (nums[mid] > nums[r] and (target > nums[mid] or target <= nums[r])) or \
   (nums[mid] <= nums[r] and nums[mid] < target <= nums[r]):
                l = mid + 1
            else:
            # elif mid < r and target < r:
                r = mid - 1

        print("next", l, mid, r)
        return -1
