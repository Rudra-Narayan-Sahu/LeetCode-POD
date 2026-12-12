class Solution(object):
    def trap(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        lm,rm=0,0
        l,r=0,len(height)-1
        area=0
        while l<r:
            lm=max(lm,height[l])
            rm=max(rm,height[r])
            if lm<rm:
                area+=(lm-height[l])
                l+=1
            else:
                area+=(rm-height[r])
                r-=1
        return area
        