class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def falling_leaves(leaves):
    ans = []
    leaves.reverse()
    root = TreeNode(leaves[0][0])
    def tree_building(node, seqs):
        left_seqs = []
        right_seqs = []
        curr = node.val
        for seq in seqs[1:]:
            sep = len(seq)
            for idx, char in enumerate(seq):
                if ord(char) > ord(curr):
                    sep = idx
                    break
            if sep > 0:
                left_seqs.append(seq[:sep])
            if sep < len(seq):
                right_seqs.append(seq[sep:])
        if left_seqs:
            node.left = TreeNode(left_seqs[0][0])
            tree_building(node.left, left_seqs)
        if right_seqs:
            node.right = TreeNode(right_seqs[0][0])
            tree_building(node.right, right_seqs)
    tree_building(root, leaves)
    def preorder(node):
        if not node:
            return
        ans.append(node.val)
        preorder(node.left)
        preorder(node.right)
    preorder(root)
    return ''.join(ans)

if __name__ == '__main__':
    while True:
        is_over = False
        data = []
        while True:
            s = input()
            if s == '*':
                break
            elif s == '$':
                is_over = True
                break
            data.append(list(s))
        print(falling_leaves(data))
        if is_over:
            break
