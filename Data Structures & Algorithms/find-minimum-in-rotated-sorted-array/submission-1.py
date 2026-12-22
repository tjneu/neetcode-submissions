class Solution:
    def findMin(self, nums: List[int]) -> int:

        res = nums[0]
        l, r = 0, len(nums)-1

        while l <= r:
            if nums[l] < nums[r]:
                res = min(res, nums[l])
                break
            
            mid = (l+r) // 2
            print(nums[mid])
            res = min(res, nums[mid])

            if nums[mid] >= nums[l]:
                l = mid + 1
            else:
                r = mid - 1

        return res

        
        # def binary_search(left, right):

        #     if left >= right:
        #         print(left, right)
        #         return nums[left]

        #     mid = ((right-left) // 2) + left
        #     print(left, mid, right)
        #     print(nums[left], nums[mid], nums[right-1], "\n")

        #         # 6 > 1 and 1 < 2
        #     if nums[left] > nums[mid] and nums[mid] < nums[mid+1]:
        #         return binary_search(left, mid)
            
        #     elif nums[right-1] < nums[mid] and nums[mid-1] < nums[mid]:
        #         return binary_search(mid+1, right)

        # return binary_search(0, len(nums))