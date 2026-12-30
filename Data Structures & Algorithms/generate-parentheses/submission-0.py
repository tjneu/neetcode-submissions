class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        if n == 1:
            return ["()"]

        result = []
        # open, close = 0, 0

        def helper(slate, open, close):

            if open == n and close == n:
                result.append("".join(slate[:]))
                return

            if open < n:
                slate.append("(")
                helper(slate, open+1, close)
                slate.pop()
            if close < open:
                slate.append(")")
                helper(slate, open, close+1)
                slate.pop()

        helper([], 0, 0)
        return result