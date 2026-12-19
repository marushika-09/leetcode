class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        result=set()
        maxl=0
        l=0
        for r in range(len(s)):
            while s[r] in result:
                result.remove(s[l])
                l+=1
            result.add(s[r])
            maxl=max(maxl,r-l+1)
        return maxl            

