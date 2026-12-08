class Solution(object):
    def sortedSquares(self, nums):
        left,right = 0, len(nums) - 1
        squares = [0] * len(nums)
        write = len(nums) - 1
        while right >= left:
            if abs(nums[left]) >= abs(nums[right]):
                squares[write] = nums[left] ** 2
                left += 1
            else:
                squares[write] = nums[right] ** 2
                right -= 1
            write -= 1
        return squares
        