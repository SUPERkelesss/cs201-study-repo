from math import factorial
def legal_pop_num(n):
    if n==0:
        return 0
    # mapping = {}
    # def legal_count(stack, remain):
    #     if remain == 0:
    #         return 1
    #     elif stack==0:
    #         return query(stack+1, remain-1)
    #     else:
    #         return query(stack+1, remain-1) + query(stack-1, remain)
    # def query(stack, remain):
    #     if (stack, remain) in mapping:
    #         return mapping[(stack, remain)]
    #     result = legal_count(stack, remain)
    #     mapping[(stack, remain)] = result
    #     return result
    # return(legal_count(0, n)) #递归写出来不能用
    result = 1
    for i in range(1, n+1):
        result = result*(4*i-2)//(i+1)
    return result

print(legal_pop_num(int(input())))