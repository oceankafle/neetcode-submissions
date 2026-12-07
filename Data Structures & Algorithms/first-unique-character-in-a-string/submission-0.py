class Solution:
    def firstUniqChar(self, s: str) -> int:
        res = -1 # init the idx with -1
        charFreq = {} # use dict to keep track of charFreq

        for i in range(len(s)):
            charFreq[s[i]] = 1 + charFreq.get(s[i], 0)

        
        for i in range(len(s)):
            if charFreq.get(s[i]) == 1:
                return i

        return -1
