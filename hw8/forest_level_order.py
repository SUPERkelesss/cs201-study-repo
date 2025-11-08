from collections import deque

class Treenode:
    def __init__(self, val=0, firstChild = None, nextSibling = None):
        self.val = val
        self.firstChild = firstChild
        self.nextSibling = nextSibling

def forest_storage():
    n = int(input())
    ans = []
    for _ in range(n):
        rawList = input().split()
        treeList = []
        for i in range(len(rawList)//2):
            treeList.append((rawList[2*i], int(rawList[2*i+1])))

        root = Treenode(treeList[0][0])
        queue = deque()
        if treeList[0][1]>0:
            queue.append((root, treeList[0][1]))
        
        index = 1
        while queue and index < len(treeList):
            curParent, remainingChild = queue.popleft()
            prevChild = None

            for _ in range(remainingChild):

                val, childCount = treeList[index]
                newChild = Treenode(val)
                if not prevChild:
                    curParent.firstChild = newChild
                else:
                    prevChild.nextSibling = newChild
                prevChild = newChild
            
                if childCount > 0:
                    queue.append((newChild, childCount))
            
                index += 1

        def postOrder(node):
            if not node:
                return
            postOrder(node.firstChild)
            ans.append(node.val)
            postOrder(node.nextSibling)
        postOrder(root)

    print(" ".join(ans))

forest_storage()
