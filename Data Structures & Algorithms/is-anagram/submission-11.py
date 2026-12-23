class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
    

    #chceck the length of the string
    #iterate through the string one character at a timne
    #holder for char 1 and hodler for  char 2
    #so if for instance a  character is found in s that was in t we delete it from t
    #theoretically this would lead us to an empty string that is '' which means  we have an anagram valid.

        if len(s) != len(t):
            return False



        for char in s :
            if char in t:
                t = t.replace(char, "", 1)
            else:
                return False

        return t == ""