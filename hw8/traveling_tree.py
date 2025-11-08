class TreeNode:
    def __init__(self, val=0, firstChild = None, nextSibling = None):
        self.val = val
        self.firstChild = firstChild
        self.nextSibling = nextSibling

def travling():
    n = int(input())
    treeDict = {}
    for _ in range(n):
        inputList = list(map(int, input().split()))
        nodeVal = inputList.pop(0)
        treeDict[nodeVal] = inputList
    for nodeVal in treeDict:
        flag = 0
        for values in treeDict.values():
            if nodeVal in values:
                flag = 1
                break
        if flag == 0:
            rootVal = nodeVal
            break
    root = TreeNode(rootVal)

    def tree_building(node):
        curList = treeDict[node.val]
        if not curList:
            return
        preChild = None
        curList_sorted = sorted(curList)
        for childNodeVal in curList_sorted:
            newChild = TreeNode(childNodeVal)
            if not preChild:
                node.firstChild = newChild
            else:
                preChild.nextSibling = newChild
            tree_building(newChild)
            preChild = newChild
    tree_building(root)

    ans = []
    def ascending_traveling(node):
        if not node:
            return
        parentVal = node.val
        curChild = node.firstChild
        while curChild and curChild.val < parentVal:
            ascending_traveling(curChild)
            curChild = curChild.nextSibling
        ans.append(parentVal)
        while curChild:
            ascending_traveling(curChild)
            curChild = curChild.nextSibling

    ascending_traveling(root)

    print("\n".join(map(str,ans)))

travling()