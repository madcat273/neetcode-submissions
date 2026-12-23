class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        seen = set()
        i = 0

        while i < len(nums):
            # have we already come across this number?
            if nums[i] in seen:
                return True

            # if not, remember it for later
            seen.add(nums[i])
            i += 1

        return False


            
               
            
        

        