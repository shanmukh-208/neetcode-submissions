class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums=sorted(nums)
        lst=[]
        for i in range(len(nums)-1):
            left=i+1
            right=len(nums)-1
            while left < right:
                sum_2=nums[left]+nums[right]
                if sum_2==-1*nums[i]:
                    temp=[nums[i],nums[left],nums[right]]
                    if temp not in lst:
                        lst.append(temp)
                if sum_2 > -1*nums[i]:
                    right-=1
                else:
                    left+=1
        print(lst)
        return lst