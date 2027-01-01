class Solution:
    def maxProduct(self, nums):
        max_Product=mxp=mnp=nums[0]
        for i in range(1,len(nums)):
            if nums[i]<0:
                mxp,mnp=mnp,mxp
            mxp=max(nums[i],mxp*nums[i])
            mnp=min(nums[i],mnp*nums[i])
            max_Product=max(max_Product,mxp)
        return max_Product