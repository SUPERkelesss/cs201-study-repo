import re

sen = input()
print("YES" if re.match(".*h.*e.*l.*l.*o",sen) else "NO")