class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = collections.defaultdict(list)
        for s in nums:
            key = s
            dic[key].append(s)
        dic = dict(sorted(dic.items(), key=lambda x: len(x[1]), reverse=True))
        k_values = list(dic.keys())[:k]
        return k_values
        


