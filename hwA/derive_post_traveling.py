class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
def derive_post_traveling(n, pre_order):
    root = TreeNode(pre_order[0])
    def building(node, l_index, r_index):
        if l_index >= r_index:
            return
        split_index = r_index+1
        for i in range(l_index+1, r_index+1):
            if pre_order[i]>node.val:
                split_index = i
                break

        if l_index+1 <= split_index-1:
            node.left = TreeNode(pre_order[l_index+1])
            building(node.left, l_index+1, split_index-1)
        if split_index <= r_index:
            node.right = TreeNode(pre_order[split_index])
            building(node.right, split_index, r_index)

    building(root, 0, n-1)

    post_order = []
    def post_traveling(node):
        if not node:
            return
        post_traveling(node.left)
        post_traveling(node.right)
        post_order.append(node.val)
    post_traveling(root)
    return " ".join(map(str, post_order))

n = int(input())
pre_order = list(map(int, input().split()))
print(derive_post_traveling(n, pre_order))