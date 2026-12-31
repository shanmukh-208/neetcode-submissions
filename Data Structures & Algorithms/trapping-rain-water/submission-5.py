class Solution:
    def trap(self, height: List[int]) -> int:
        left,right=0,1
        count=0
        result=0
        while right!=len(height):
            if height[left] > height[right]:
                diff=height[left]-height[right]
                count+=diff
                right+=1
                if right==len(height)-1:
                    if height[left] > height[right]:
                        left+=1
                        right=left+1
                        count=0
            else:
                result+=count
                left=right
                right+=1
                count=0
        print(result)
        return result
            


