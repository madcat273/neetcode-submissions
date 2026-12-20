#class Solution:
#    def twoSum(self, nums: List[int], target: int) -> List[int]:
        

        #ok so im given 2 values right and im looking for a tgraget value
        # im goign to set a holder 1 and holder 2 and work from there
        # holder 1 will be list[0] and holder 2 will be list[1]
        #next i will check holder 1  +holder 2 = target if true we are good else we will index holder 2 by 1 value.
        #than  i will repeat this till we are done.


   #     holder = []
    #    i=0
    #    j=1

     #   while i <  len(nums):
      #      j=i+1
     #       while j < len(nums):
      #          if ((nums[i] + nums[j]) == target):
       #             holder.append(i)
        #            holder.append(j)
       #             return holder
       #         else:
        #            j+=1
       #     
         #   i+=1

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        solution = []
        for num in nums:
            ntarget = target - num
            for num2 in nums:
                if ntarget == num2:
                    print("test 1")

                    # CHANGED: moved appending the first index down into the valid case
                    # so it does not get added too early for a bad match
                    if nums.index(num) != nums.index(num2):

                        # CHANGED: append the first index here only after confirming
                        # the two indices are different
                        solution.append(nums.index(num))

                        solution.append(nums.index(num2))
                    else:

                        # CHANGED: added a duplicate-value case so lists like [5,5]
                        # can still return two different indices
                        if num == num2 and nums.count(num) > 1:

                            # CHANGED: append the first occurrence here for the duplicate case
                            solution.append(nums.index(num))

                            # CHANGED: find the next occurrence of the same number
                            # by starting the search after the first index
                            solution.append(nums.index(num, nums.index(num) + 1))
                        else:
                            continue
                    return solution