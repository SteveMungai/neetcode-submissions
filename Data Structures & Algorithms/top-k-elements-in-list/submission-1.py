class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #store frequency of each number
        fm={}
        #count frequency using dictionary
        for num in nums:
            fm[num]=fm.get(num,0)+1
        #stores[number,frequency]
        ans=[]
       
        #Build the answer list from the frequency map
        for num,freq in fm.items():
            ans.append([freq,num])
        #highest frequency first
        ans.sort(reverse=True)
        #take the first k, keep only the numbers
        return [num for freq,num in ans[:k]]
        