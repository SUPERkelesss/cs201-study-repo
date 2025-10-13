docs_num = int(input())
index = {}
for doc_id in range(docs_num):
    data = input().split()
    words = int(data.pop(0))
    for word in data:
        if word not in index:
            index[word] = []
        index[word].append(doc_id+1)

query_num = int(input())
for query_id in range(query_num):
    query = input()
    if query in index:
        result = sorted(set(index[query]))
        print(' '.join(map(str,result)))
    else:
        print("NOT FOUND")