class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anag = {}
        
        for i in strs:
            key = ''.join(sorted(i))
            if key not in anag:
                anag[key] = [i]
            else:
                anag[key].append(i)
        return list(anag.values())