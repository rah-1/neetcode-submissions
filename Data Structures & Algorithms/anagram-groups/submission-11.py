class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # goal : create freq-maps of each word

        freqmap = defaultdict(list)
        # key: dict of letter->count
        # value: words []

        for word in strs:
            wordmap = defaultdict(int)
            for c in word:
                wordmap[c] += 1
            key = tuple(sorted(wordmap.items()))
            freqmap[key].append(word)

        return list(freqmap.values()) 