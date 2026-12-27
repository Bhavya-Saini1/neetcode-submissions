class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        result = 0
        left = 0
        maxfreq = 0

        for r in range(len(s)):
            count[s[r]] = 1 + count.get(s[r], 0)
            maxfreq = max(maxfreq, count[s[r]])

            while (r - left + 1) - maxfreq > k:
                count[s[left]] -= 1
                left += 1
            
            result = max(result, r - left + 1)
        
        return result
