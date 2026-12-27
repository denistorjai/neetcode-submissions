class Solution:
    def isValid(self, s: str) -> bool:

        # Valid Stack
        Stack = []
        Brackets = {
            ')': '(',
            '}': '{',
            ']': '['
        }

        Valid = True

        # Loop Through Each Stack
        for i in s:
            if i in Brackets.values():
                Stack.append(i)
                continue
            if len(Stack) == 0:
                return False
            if i in Brackets.keys():
                if Brackets[i] != Stack[-1]:
                    return False
                Stack.pop()
        
        if len(Stack) != 0:
            return False

        return True
