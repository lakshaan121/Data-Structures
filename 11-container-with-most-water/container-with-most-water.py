class Solution:
    def maxArea(self, height: List[int]) -> int:
        left=0
        right=len(height)-1
        sum=0
        max1=0
        max_height=0
        max_water=-1
        while left<right:
            max_height=min(height[left],height[right])
            width=right-left
            water=width*max_height
            max_water=max(max_water,water)
            if height[left]<height[right]:
                left+=1
            else:
                right-=1
        return max_water

            


