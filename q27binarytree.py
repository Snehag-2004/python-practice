
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def invertTree(root):
    if root is None:
        return None

    root.left, root.right = root.right, root.left

    invertTree(root.left)
    invertTree(root.right)

    return root


# Create binary tree
root = TreeNode(4)
root.left = TreeNode(2)
root.right = TreeNode(7)

root.left.left = TreeNode(1)
root.left.right = TreeNode(3)

root.right.left = TreeNode(6)
root.right.right = TreeNode(9)

# Invert tree
invertTree(root)


# Print tree in level order
from collections import deque

queue = deque([root])

while queue:
    node = queue.popleft()
    print(node.val, end=" ")

    if node.left:
        queue.append(node.left)

    if node.right:
        queue.append(node.right)
