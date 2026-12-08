class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen=set()
        array=[]
        left=0
        right=(len(s)-1)
        maxLength=0

        #right pointer
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left+=1
            seen.add(s[right])
            maxLength=max(maxLength,right-left+1)
        return maxLength
