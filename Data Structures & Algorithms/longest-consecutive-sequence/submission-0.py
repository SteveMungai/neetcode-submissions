class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hS=set()
        res=0

        #Hash all array elements
        for i in nums:
            hS.add(i)
        
        # Check each possible sequence from the start 
        # then update length
        for i in nums:
        # If current element is the starting element of a sequence  
            if i in hS and (i-1) not in hS:
                #check next elements in the sequence
                curr=i
                count=0
                while curr in hS:
                    curr+=1
                    count+=1
                #Update the length
                res=max(res,count)

        return res

        