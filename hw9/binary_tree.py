def Nodes_in_the_tree(target, nodesNum):
    layers = 1
    lastLayerNodes = 1
    while nodesNum > lastLayerNodes:
        nodesNum -= lastLayerNodes
        layers += 1
        lastLayerNodes *= 2
    lastLayerRemain = nodesNum
    targetLayers = 1
    targetLastLayerNodes = 1
    while target > targetLastLayerNodes:
        target -= targetLastLayerNodes
        targetLayers += 1
        targetLastLayerNodes *= 2
    targetLastLayerRemain = target
    fullLayers = layers - targetLayers
    fullLayersNodes = 2**(fullLayers)
    lastLayerTargetNodes = lastLayerRemain - (targetLastLayerRemain-1) * fullLayersNodes
    if lastLayerTargetNodes > 0:
        if lastLayerTargetNodes > fullLayersNodes:
            return (fullLayersNodes - 1 + fullLayersNodes)
        else:
            return (fullLayersNodes - 1 + lastLayerTargetNodes)
    else:
        return (fullLayersNodes - 1)

while True:
    m, n = map(int, input().split())
    if m == 0 and n == 0:
        break
    print(Nodes_in_the_tree(m, n))