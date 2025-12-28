from typing import List
import collections


class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ans = []
        def backtrack(remain, balance, sol):
            if remain == 0:
                for _ in range(balance):
                    sol.append(')')
                ans.append(''.join(sol[:]))
                return
            else:
                sol.append('(')
                backtrack(remain - 1, balance + 1, sol)
                sol.pop()
                if balance > 0:
                    sol.append(')')
                    backtrack(remain, balance - 1, sol)
                    sol.pop()
        backtrack(n, 0, [])
        return ans



print(Solution().generateParenthesis(3))