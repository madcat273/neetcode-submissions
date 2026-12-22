class Solution:
    def isPalindrome(self, s: str) -> bool:
        d = ""

        for c in s:
            #fucntion that will set that character to alphanumeric so first i wanna remove all the spaces and  the symbols that arent alpha numeric
            if c.isalnum():
               d += c.lower()
        return d == d[::-1]
        
        
            