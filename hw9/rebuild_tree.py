class TreeNode:
    def __init__(self, val, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right

def Rebuild_Tree(preOrder, inOrder):
    root = TreeNode(preOrder[0])
    def building(preOrder, inOrder, curParent):
        rootVal = preOrder[0]
        rootIndex = inOrder.find(rootVal)
        leftInOrder = inOrder[:rootIndex]
        rightInOrder = inOrder[rootIndex + 1:]
        leftPreOrder = preOrder[1:1+len(leftInOrder)]
        rightPreOrder = preOrder[1+len(leftInOrder):]
        if leftInOrder:
            curParent.left = TreeNode(leftPreOrder[0])
            building(leftPreOrder, leftInOrder, curParent.left)
        if rightInOrder:
            curParent.right = TreeNode(rightPreOrder[0])
            building(rightPreOrder, rightInOrder, curParent.right)

    building(preOrder, inOrder, root)
    ans = []
    def postOrder(node):
        if not node:
            return
        postOrder(node.left)
        postOrder(node.right)
        ans.append(node.val)
    postOrder(root)

    print(''.join(ans))

try:
    while True:
        preOrder, inOrder = input().split()
        Rebuild_Tree(preOrder, inOrder)
except EOFError:
    pass

