class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res=[] #collect every permutation

        #generate permutations through swapping
        def recurPermute(index):
            if index==len(nums):
                res.append(nums[:]) #save a copy
                return
            
            for i in range(index,len(nums)):
                nums[index],nums[i]=nums[i],nums[index] #put nums[i] at this position
                #fix current position and recurse
                recurPermute(index+1)

                #backtrack
                nums[index],nums[i]=nums[i],nums[index]
        
        recurPermute(0)
        return res

        