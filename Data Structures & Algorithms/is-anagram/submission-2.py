class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_freq = {}
        t_freq = {}

        for char in s :
            if char not in s_freq:
                s_freq[char] = 1
            else:
                s_freq[char] += 1
        
        for tchar in t:
            if tchar not in t_freq:
                t_freq[tchar] = 1
            else:
                t_freq[tchar] += 1
        
        return s_freq == t_freq 
        
        