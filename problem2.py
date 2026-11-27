def size(node):
    if node is None:
        return 0
    return 1 + size(node.left) + size(node.right)


def height(node):
    if node is None:
        return -1
    return 1 + max(height(node.left), height(node.right))


def iterative_size(root):
    if root is None:
        return 0

    queue = [root]
    count = 0
    index = 0

    while index < len(queue):
        node = queue[index]
        index += 1
        count += 1

        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)

    return count


print("size =", size(root))
print("height =", height(root))
print("iterative_size =", iterative_size(root))
