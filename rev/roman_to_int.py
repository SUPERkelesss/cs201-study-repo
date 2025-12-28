def roman_to_int(s):
    dict = {'M':1000, 'D':500, 'C':100, 'L':50, 'X':10, 'V':5, 'I':1}
    r_list = list(s)
    num = 0
    for idx, symbol in enumerate(r_list):
        if idx < len(r_list) - 1:
            if dict[r_list[idx]] < dict[r_list[idx + 1]]:
                num -= dict[r_list[idx]]
                continue
        num += dict[symbol]
    return num

def int_to_roman(num):
    r_list = []
    dict = {1000: 'M', 500: 'D', 100: 'C', 50: 'L', 10: 'X', 5: 'V', 1: 'I'}
    levels = [1000, 100, 10, 1]
    while num > 0:
        for level in levels:
            count = num // level
            num = num % level
            if count < 4:
                r_list += [dict[level] * count]
            elif count == 4:
                r_list += [dict[level], dict[5 * level]]
            elif 4 < count < 9:
                r_list += [dict[5 * level]] + [dict[level] * (count-5)]
            elif count == 9:
                r_list += [dict[level], dict[10 * level]]
    return ''.join(r_list)

if __name__ == '__main__':
    s = input()
    if s.isdigit():
        print(int_to_roman(int(s)))
    else:
        print(roman_to_int(s))