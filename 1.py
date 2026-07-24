class Solution(object):
    def twoSum(self, nums, target):
        op={}
        for i,j in enumerate(nums):
            diff = target - j
            if diff in op:
                return [op[diff],i]
            op[j]=i