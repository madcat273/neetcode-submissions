class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        

        #ok so im given 2 values right and im looking for a tgraget value
        # im goign to set a holder 1 and holder 2 and work from there
        # holder 1 will be list[0] and holder 2 will be list[1]
        #next i will check holder 1  +holder 2 = target if true we are good else we will index holder 2 by 1 value.
        #than  i will repeat this till we are done.


        holder = []
        i=0
        j=1




        while i <  len(nums):
            j=i+1
            while j < len(nums):
                if ((nums[i] + nums[j]) == target):
                    holder.append(i)
                    holder.append(j)
                    return holder
                else:
                    j+=1
            
            i+=1

