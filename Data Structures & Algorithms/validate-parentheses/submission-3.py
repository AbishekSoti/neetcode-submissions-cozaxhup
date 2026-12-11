class Solution:
    def isValid(self, s: str) -> bool:
        stack = list()

        for c in s:
            if c =='{' or c=='(' or c=='[':
                stack.append(c)

            if c == "}" or c ==')' or c ==']':

                if len(stack)!=0 and ((stack[-1] == "(" and c == ")") or (stack[-1] == "[" and c == "]") or (stack[-1] == "{" and c == "}")):           
                    stack.pop()
                else:
                    return False
        return True if len(stack)==0 else False

