inf=1000
visited=[]
leaves=[]

def ab(node,alpha ,beta,ismax,path):
    visited.append(path)
    if type(node)==int:
        leaves.append(path)
        return node
    if ismax:
        best=-inf
        for i in range(len(node)):           
            v=ab(node[i],alpha,beta,False,path+str(i)+",")
            if v>best:
                best=v
            if best>alpha:
                alpha=best
            if beta<=alpha:
                break
        return best
    
    else:
        best=inf
        for i in range(len(node)):           
            v=ab(node[i],alpha,beta,True,path+str(i)+",")
            if v<best:
                best=v
            if best<beta:
                beta=best
            if beta<=alpha:
                break
        return best

def count_nodes(node):
    if type(node) == int:
        return 1
    total = 1
    for c in node:
        total = total + count_nodes(c)
    return total

def count_leaves(node):
    if type(node) == int:
        return 1
    total = 0
    for c in node:
        total = total + count_leaves(c)
    return total

def show(node, path, level):
    pad = "    " * level
    if path in visited:
        mark = ""
    else:
        mark = "   <-- PRUNED"
    if type(node) == int:
        print(pad + str(node) + mark)
    else:
        if level % 2 == 0:
            print(pad + "MAX" + mark)
        else:
            print(pad + "MIN" + mark)
        for i in range(len(node)):
            show(node[i], path + str(i) + ",", level + 1)

tree = eval(input("Enter tree: "))
root = ab(tree, -inf, inf, True, "")

print("Tree:")
show(tree, "", 0)
print("Root value =", root)
print("Total nodes =", count_nodes(tree))
print("Nodes evaluated =", len(visited))
print("Pruned nodes =", count_nodes(tree) - len(visited))
print("Total leaf nodes =", count_leaves(tree))
print("Leaf nodes evaluated =", len(leaves))
print("Leaf nodes pruned =", count_leaves(tree) - len(leaves))