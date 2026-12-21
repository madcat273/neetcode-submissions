class Solution:

    def encode(self, strs: List[str]) -> str:
        #take in a list of strings
        holder = ""
        for s in strs:
            holder += str(len(s)) + "#" + s
        return holder;

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j]) 
            result.append(s[j + 1 : j + 1 + length])   # the actual word
            i = j + 1 + length    

        return result;
            
