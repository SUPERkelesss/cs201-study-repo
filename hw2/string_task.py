import re

s = input()
s = s.lower()
s = re.sub(r'[aeiouy]', '', s)
s = re.sub(r'(.)', r'.\1', s)

print(s)