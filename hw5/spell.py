spell = input()
max = 0
stack = [-1]

for index in range(len(spell)):
    if spell[index] == '(':
        stack.append(index)
    else:
        if len(stack)>1:
            stack.pop()
            length = index - stack[-1]
            if length>max:
                max = length
        else:
            stack = [index]

print(max)