class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        chars = []
        newS = s.lower()

        for c in range(len(s)):
            if newS[c].isalnum():
                chars.append(newS[c])

        right = len(chars) - 1

        while left < right:
            if chars[left] != chars[right]:
                return False
            else:
                left += 1
                right -= 1
        
        return True