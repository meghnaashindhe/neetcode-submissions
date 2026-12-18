class Solution:
    def isValid(self, s: str) -> bool:
        check = []
        pairs = {')':'(', '}':'{', ']':'['}
        for i in s:
            if i in '({[':
                check.append(i)
            else:
                if not check or check[-1] != pairs[i]:
                    return False
                check.pop()
        return not check