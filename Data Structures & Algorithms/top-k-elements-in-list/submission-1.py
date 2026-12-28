class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        top = []

        for i in range(len(nums)):
            freq[nums[i]] = freq.get(nums[i], 0) + 1
        for i in range(k):
           val = max(freq, key=freq.get)
           top.append(val)
           del freq[val]
        
        return top
        