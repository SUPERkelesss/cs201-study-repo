from collections import deque
class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def guess_BT(mid_order, post_order):
    root = TreeNode(post_order[-1])
    def building(node, mid_le, mid_ri, pos_le, pos_ri):
        root_val = post_order[pos_ri]
        split_index = mid_order.index(root_val)
        left_childs = split_index - mid_le
        right_childs = mid_ri - split_index
        if left_childs > 0:
            node.left = TreeNode(post_order[pos_le+left_childs-1])
            building(node.left, mid_le,split_index-1 , pos_le, pos_le+left_childs-1)
        if right_childs > 0:
            node.right = TreeNode(post_order[pos_le+left_childs+right_childs-1])
            building(node.right,split_index+1 , mid_ri, pos_le+left_childs, pos_ri-1)
    building(root, 0, len(mid_order)-1, 0, len(mid_order)-1)

    queue = deque([root])
    level_order = []
    while queue:
        node = queue.popleft()
        level_order.append(node.val)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return "".join(level_order)

n = int(input())
for _ in range(n):
    mid_order = list(input())
    post_order = list(input())
    print(guess_BT(mid_order, post_order))