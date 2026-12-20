class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

    #i is going to be treated as a holder of sorts    
        i = 0


    #while loop number 1 is used to go through the entire loop of nums however big
    #it is.
        while i < len(nums):

            #j is a holder that is used inorder to compare first number with next number
            j = i + 1


            #while loop is to check the value of j to increment it eventually
            while j < len(nums):


                #if loop to check and compare if wrong i will incrrement j to check the next value
                if nums[i] == nums[j]:
                    return True
                j += 1

            i += 1

        return False


            
               
            
        

        