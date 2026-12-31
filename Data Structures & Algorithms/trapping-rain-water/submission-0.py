class Solution:
    def trap(self, height: List[int]) -> int:
        left,right=0,1
        count=0
        while right!=len(height):
            if height[left] > height[right]:
                diff=height[left]-height[right]
                count+=diff
                right+=1
            else:
                result=count
                left=right
                right+=1
        print(result)
        return result
            


