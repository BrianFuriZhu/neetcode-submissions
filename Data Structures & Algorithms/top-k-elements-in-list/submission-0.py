class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dct = {}
        lst = []
        for i in nums:
            dct[i] = dct.get(i,0)+1
        for i in range(k):
            lst.append(max(dct, key=dct.get))
            dct.pop(max(dct, key=dct.get))



        return lst[::-1]