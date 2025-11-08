class Solution:
    def partition(self, s: str):
        def is_rev(s):
            le = 0
            ri = len(s)-1
            while ri-le>0 :
                if s[le] != s[ri]:
                    return False
                ri -= 1
                le += 1
            return True

        res = []

        def backtracking(s, cur_res):
            if len(s) == 0:
                res.append(cur_res)
            if len(s) == 1:
                cur_res.append(s)
                res.append(cur_res)
                return
            for i in range(len(s)):
                s1 = s[0:i+1]
                s2 = s[i+1:len(s)]
                if is_rev(s1):
                    cur_res.append(s1)
                    backtracking(s2, cur_res)
                    cur_res.pop()
                else:
                    pass
        
        backtracking(s, [])
        return res

print(Solution.partition(1,input()))