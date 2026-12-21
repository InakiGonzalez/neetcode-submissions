class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = []
        anagrams = defaultdict(list)
        base = ord('a')

        for s in strs:
            key = [0] * 26
            for c in s:
                key[base - ord(c)] += 1
            anagrams[tuple(key)].append(s)
        
        for v in anagrams.values():
            res.append(v)
        return res

        