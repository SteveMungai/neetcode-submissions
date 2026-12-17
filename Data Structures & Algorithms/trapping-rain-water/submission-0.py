class Solution:
    def trap(self, height: List[int]) -> int:
        #use a stack
        stack=[]
        res=0

        for i in range(len(height)):
       
            # Pop all items smaller than arr[i]
            while stack and height[stack[-1]] < height[i]:
                pop_height = height[stack.pop()]

                if not stack:
                    break

            
                distance = i - stack[-1] - 1

                water = min(height[stack[-1]], height[i])

                # Find the amount of water
                water -= pop_height

                res += distance * water
            stack.append(i)

        return res

        