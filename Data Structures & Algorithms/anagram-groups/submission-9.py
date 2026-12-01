from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        res = defaultdict(list)
        for word in strs:
            tmp = [0] * 26
            for letter in word.lower():
                tmp[ord(letter) - ord('a')] += 1
            res[tuple(tmp)].append(word)

        return list(res.values())

        