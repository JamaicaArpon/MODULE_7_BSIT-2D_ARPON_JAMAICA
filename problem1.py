class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


root = Node(15)
root.left = Node(10)
root.right = Node(25)

root.left.left = Node(4)
root.left.right = Node(12)
root.left.left.left = Node(2)
root.left.left.right = Node(6)

root.right.left = Node(20)
root.right.right = Node(30)


def inorder(node, values):
    if node is not None:
        inorder(node.left, values)
        values.append(node.value)
        inorder(node.right, values)


def preorder(node, values):
    if node is not None:
        values.append(node.value)
        preorder(node.left, values)
        preorder(node.right, values)


def postorder(node, values):
    if node is not None:
        postorder(node.left, values)
        postorder(node.right, values)
        values.append(node.value)


def level_order(root):
    if root is None:
        return []

    values = []
    queue = [root]
    index = 0

    while index < len(queue):
        node = queue[index]
        index += 1
        values.append(node.value)

        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)

    return values


inorder_values = []
preorder_values = []
postorder_values = []

inorder(root, inorder_values)
preorder(root, preorder_values)
postorder(root, postorder_values)
level_order_values = level_order(root)

print("Inorder:", *inorder_values)
print("Preorder:", *preorder_values)
print("Postorder:", *postorder_values)
print("Level-order:", *level_order_values)
