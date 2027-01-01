class Solution:
    def isValid(self, s: str) -> bool:
        lst = []
        pairs = {']': '[', ')': '(', '}': '{'}

        for ch in s:
            if ch in '([{':
                lst.append(ch)
            elif ch in pairs:
                if not lst or lst[-1] != pairs[ch]:
                    return False
                lst.pop()
            else:
                return False

        return not lst
