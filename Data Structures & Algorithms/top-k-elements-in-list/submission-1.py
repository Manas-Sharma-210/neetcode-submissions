class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for i in range(len(nums)):
            freq[nums[i]] = freq.get(nums[i], 0)+1
        sorted_freq = sorted(freq.items(), key=lambda items: items[1], reverse=True)
        keys = [pair[0] for pair in sorted_freq]
        sliced = keys[:k]
        return sliced
