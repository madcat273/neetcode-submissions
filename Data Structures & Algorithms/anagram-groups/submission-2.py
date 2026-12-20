class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:






#THIS CODE IS GOING TO FIRST TAKE IN THE LIST

#take each  element of strs and check it with each other element of strs i wanna order each string alhoabetically
        holder = []
        answer = []
        used = [False] * len(strs)

        i = 0

        while i < len(strs):

            holder = []
            j = i + 1

            if used[i] != True:

                holder.append(strs[i])
                used[i] = True

                while j < len(strs):

                    if used[j] != True:

                        if len(strs[i]) == len(strs[j]):

                            if sorted(strs[i]) == sorted(strs[j]):
                                holder.append(strs[j])
                                used[j] = True

                    j += 1

                answer.append(holder.copy())

            i += 1

        return answer



