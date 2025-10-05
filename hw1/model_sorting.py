import re
n = int(input())
models = {}

for i in range(n):
    name, param = input().split("-")
    
    if re.match(".*M",param):
        value = float(param[:-1])
    elif re.match(".*B",param):
        value = float(param[:-1]) * 1000
    
    if name not in models:
        models[name] = []
    
    models[name].append((value, param))

sorted_models = sorted(models.items())

for name, params in sorted_models:
    params.sort(key=lambda x: x[0])
    param_strs = [param for _, param in params]
    print(f"{name}: {', '.join(param_strs)}")