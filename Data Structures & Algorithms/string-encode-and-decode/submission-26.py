class Solution:

    def encode(self, strs: List[str]) -> str:
        # encode the string with the number + "#" + the string
        encoded = ""
        for string in strs:
            num = str(len(string))

            #new = num + "#" + string
            encoded += num + "#" + string

        return encoded


    def decode(self, s: str) -> List[str]:
        # decode the string by extracting the string len first, then adding it to 
        # the final res arr by splicing idx's
        i = 0
        res = []
        j = i

        while i < len(s):
            if s[j] == "#":
                # everything before this is the number
                num = int(s[i:j]) # extracts the number for us
                word = s[j+1:j+1+num]
                #print(word)
                res.append(word)
                i = j + 1 + num
                j = i
            else:
                j += 1
        return res
            

        

