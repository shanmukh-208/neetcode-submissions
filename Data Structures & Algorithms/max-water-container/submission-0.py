class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left,right=0,len(heights)-1
        best=0
        while left < right:
            width=right-left
            height=min(heights[left],heights[right])
            area=width*height
            if area > best:
                best=area
            if height==heights[left]:
                left+=1
            else:
                right-=1
        print(best)
        return best