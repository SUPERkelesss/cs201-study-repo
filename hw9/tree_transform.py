class TreeNode:
    def __init__(self, parentDepth = 0, left=None, right=None, parent = None):
        self.left = left
        self.right = right
        self.parent = parent
        self.pDepth = parentDepth

def tree_transform(s):
    h1 = 0
    h2 = 0
    curh1 = 0
    curh2 = 0
    root = TreeNode(0)
    curNode = root

    for act in s:
        if act == 'd':
            curh1 += 1
            if curNode.left == None:
                curNode.left = TreeNode(1)
                curNode.left.parent = curNode
                curNode = curNode.left
            else:
                count_depth = 2
                curNode = curNode.left
                while curNode.right:
                    count_depth += 1
                    curNode = curNode.right
                curNode.right = TreeNode(count_depth)
                curNode.right.parent = curNode
                curNode = curNode.right
            curh2 += curNode.pDepth
        if act == 'u':
            curh1 -= 1
            for _ in range(curNode.pDepth):
                curNode = curNode.parent
                curh2 -= 1

        h1 = max(h1, curh1)
        h2 = max(h2, curh2)

    print(f"{h1} => {h2}")

tree_transform(input())
