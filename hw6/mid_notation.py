def mid_to_reverse(array):
    stack = []
    result = []
    for elem in array:
        if elem == ')':
            while stack[-1] != '(':
                result.append(stack.pop())
            stack.pop()
        elif elem in '*/':
            while stack and stack[-1] in '*/':
                result.append(stack.pop())
            stack.append(elem)
        elif elem in '+-':
            while stack and stack[-1] in '+-*/':
                result.append(stack.pop())
            stack.append(elem)
        elif elem in '(':
            stack.append(elem)
        else:
            result.append(elem)
    while stack:
        result.append(stack.pop())
    return result

n = int(input())
for _ in range(n):
    equa = input()
    array = []
    temp = ''
    for elem in equa:
        if elem in '+-*/()':
            if temp:
                array.append(temp)
            array.append(elem)
            temp = ''
        elif elem == ' ':
            pass
        else:
            temp += elem
    if temp:
        array.append(temp)
    print(' '.join(mid_to_reverse(array)))