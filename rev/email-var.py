import re

def is_email(s: str) -> bool:
    var = re.match(r'^[^@\.]+(\.[^@\.]+)*@[^@\.]+(\.[^@\.]+)+$', s)
    return True if var else False

if __name__ == '__main__':
    while True:
        try:
            s = input()
            print('YES' if is_email(s) else 'NO')
        except EOFError:
            break
