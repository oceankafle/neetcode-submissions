class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # for each string in strs, we want to create a tuple as the dict key, then list as v
        alphaFreq = defaultdict(list)
        final = []

        for string in strs:
            alpha = [0] * 26
            for char in string:
                # "act", "pots", "tops", "cat", "stop", "hat"
                alpha[ord(char) - ord('a')] += 1
            
            alphaFreq[tuple(alpha)].append(string) # tuple as dict, append the word
        
        return list(alphaFreq.values())
        
        