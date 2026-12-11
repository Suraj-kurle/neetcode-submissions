class Solution:
    def isPalindrome(self, s: str) -> bool:
        tmp = ""
        
        for ch in s:
            if ch.isalnum():
                tmp = tmp + ch
        return tmp.lower() == tmp[::-1].lower()
        