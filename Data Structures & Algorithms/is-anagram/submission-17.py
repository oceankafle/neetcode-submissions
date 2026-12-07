class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # maintain two dictionaries, count their charFreq to check for anagram

        # edge case
        if len(s) != len(t):
            return False
        
        sDict = {}
        tDict = {}

        # populate both dictionaries at once
        for i in range(len(s)):
            sDict[s[i]] = sDict.get(s[i], 0) + 1
            tDict[t[i]] = tDict.get(t[i], 0) + 1
        
        print("This is the final...", sDict)
        print("This is the final...", tDict)

        
        for char in sDict:
            if sDict[char] != tDict.get(char, 0):
                return False
        return True