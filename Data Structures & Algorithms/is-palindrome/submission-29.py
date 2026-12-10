class Solution:
    def isPalindrome(self, s: str) -> bool:
        # we maintain a left and right pointer, starting at the start and end 
        l, r = 0, len(s) - 1
        new_s = "".join(s.split())
        print(new_s)

        while l <= r:
            # case 1: both chars are alpha and the same char --> good!
            if (s[l].isalnum() and s[r].isalnum()):
                if s[l].upper() == s[r].upper():
                    l += 1
                    r -= 1
                else:
                    return False
            # one of the chars is non-alphanum so we skip that char
            else:
                if (s[l].isalnum() == False):
                    l += 1
                elif (s[r].isalnum() == False):
                    r -= 1
                elif (s[l].alnum() == False and s[r].isalnum() == False):
                    l += 1
                    r -=1 
                else:
                    return False         
        return True
        
        
        