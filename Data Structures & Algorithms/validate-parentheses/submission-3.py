class Solution:
    def isValid(self, s: str) -> bool:
        check = {")": "(", "]": "[", "}": "{"}
        stack = []

        for ch in s:
            if ch in check.values():
                stack.append(ch)
            elif ch in check:
                if stack and stack[-1] == check[ch]:
                    stack.pop()
                else:
                    return False
            else:
                return False

        return len(stack) == 0