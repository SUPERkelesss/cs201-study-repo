from collections import deque

def requests(group_dict):
    queue = deque()
    last_member_index = {}
    while True:
        req = list(input().split())
        if req[0] == "STOP":
            break

        if req[0] == "ENQUEUE":
            member = int(req[1])
            if member in group_dict:
                group_id = group_dict[member]
                if group_id in last_member_index:
                    insert_index = last_member_index[group_id] + 1
                    queue.insert(insert_index,member)
                    for group, index in list(last_member_index.items()):
                        if index >= insert_index:
                            last_member_index[group] = index + 1
                    last_member_index[group_id] = insert_index
                else:
                    queue.append(member)
                    last_member_index[group_id] = len(queue) - 1
            else:
                queue.append(member)

        if req[0] == "DEQUEUE":
            if queue:
                print(queue.popleft())
                rm_group = []
                for group, index in list(last_member_index.items()):
                    last_member_index[group] -= 1
                    if index <= 0:
                        rm_group.append(group)
                for group in rm_group:
                    del last_member_index[group]

n = int(input())
group_dict = {}
for i in range(n):
    group_list = list(map(int, input().split()))
    for member in group_list:
        group_dict[member] = i
requests(group_dict)