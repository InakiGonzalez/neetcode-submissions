class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_nums = [0] * 26
        t_nums = [0] * 26
        base = ord('a')

        for c in s:
            s_nums[base - ord(c)] += 1
        for c in t:
            t_nums[base - ord(c)] += 1
        
        return s_nums == t_nums
