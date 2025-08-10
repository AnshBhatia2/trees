class TreeNode:
    def __init__(self,data):
        self.data = data
        self.leftNode = None
        self.rightNode = None

def InorderTraversal(root):
    if root.leftNode != None:
        InorderTraversal(root.leftNode)
    print(root.data)
    if root.rightNode != None:
        InorderTraversal(root.rightNode)

def PreorderTraversal(root):
    print(root.data)
    if root.leftNode != None:
        PreorderTraversal(root.leftNode)
    if root.rightNode != None:
        PreorderTraversal(root.rightNode)

def PostorderTraversal(root):
    if root.leftNode != None:
        PostorderTraversal(root.leftNode)
    if root.rightNode != None:
        PostorderTraversal(root.rightNode)
    print(root.data)

root = TreeNode(1)
root.leftNode = TreeNode(2)
root.leftNode.leftNode = TreeNode(4)
root.leftNode.rightNode = TreeNode(5)

root.rightNode = TreeNode(3)
root.rightNode.leftNode = TreeNode(6)
root.rightNode.rightNode = TreeNode(7)

InorderTraversal(root)
print("\n")
PreorderTraversal(root)
print("\n")
PostorderTraversal(root)
