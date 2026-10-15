class Solution:
    def isValid(self, s: str) -> bool:



        this_dict = {
            '}':'{',
            ')':'(',
            ']':'['
        }

        stack = []

        for c in s:
            if c not in this_dict: #if its opening bracket
                stack.append(c)
            else: # if its closing bracket
                value = this_dict[c]
                if stack and value == stack[-1]:
                    stack.pop(-1)
                else:
                    return False



        return True if not stack else False