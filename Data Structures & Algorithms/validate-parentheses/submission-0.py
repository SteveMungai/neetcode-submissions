class Solution:
    def isValid(self, s: str) -> bool:
        # Stack 
        stack = []

        # Map each closing bracket to its matching opening bracket
        matching_bracket = {
            ")": "(",
            "]": "[",
            "}": "{"
        }

        for char in s:
            if char in matching_bracket:
                #  check if it matches the top of the stack
                top_of_stack = stack[-1] if stack else None
                if top_of_stack == matching_bracket[char]:
                    stack.pop()  #  remove the opening bracket
                else:
                    return False  # Mismatch 
            else:
                
                stack.append(char)

       
        return not stack