class Solution:
    def isValid(self, s: str) -> bool:

        if (s[0] == "]") or (s[0] == ")") or (s[0] == "}") or (len(s) % 2 != 0):
            return False

        length = len(s)
        opens = []
        

        for i in range(length):
            if (s[i] == "(") or (s[i] == "[") or (s[i] == "{"):
                opens.append(s[i])
            
            elif not opens:
                return False

            elif opens[-1] == "(":
                if s[i] != ")":
                    return False
                opens.pop()

            elif opens[-1] == "[":
                if s[i] != "]":
                    return False
                opens.pop()
            
            elif opens[-1] == "{": 
                if s[i] != "}":
                    return False
                opens.pop()

        if opens != []:
            return False
        else:
            return True  
