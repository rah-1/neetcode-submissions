class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:



        buckets = [[] for i in range(len(nums) + 1)]
        counts = defaultdict(int)
        res = []

        for n in nums:
            counts[n] += 1


        for n, c in counts.items():
            buckets[c].append(n)

        for i in range(len(buckets)-1, 0, -1):
            for c in buckets[i]:
                res.append(c)
                if len(res) == k:
                    return res
        
        return res
        



        