def reverse_notation_value():
    series = input().split() #读入
    for index in range(len(series)):
        try:
            series[index] = float(series[index])
        except:
            pass #过滤运算符并转化浮点数
    stack = []
    for element in series:
        if type(element) == float:
            stack.append(element) #数字压栈
        else:
            a = stack.pop()
            b = stack.pop()
            if element == '+':
                stack.append(a+b)
            elif element == '-':
                stack.append(b-a)
            elif element == '*':
                stack.append(a*b)
            elif element == '/':
                stack.append(b/a) #运算符出栈运算
    return '{:.2f}'.format(stack[0])

n = int(input())
for _ in range(n):
    print(reverse_notation_value())