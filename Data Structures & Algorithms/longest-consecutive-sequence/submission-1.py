class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sets=set(nums)
        lst=sorted(list(sets))
        print(lst)
        best=0
        count=0
        for i in range(len(lst)-1):
            if lst[i+1]-lst[i]==1:
                count+=1
                if best < count:
                    best=count
            else:
                count=0
        if nums!=[]:
            return best+1
        else:
            return best
