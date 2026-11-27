class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        """Insert key into the tree; ignore it if it is already present."""
        if self.root is None:
            self.root = Node(key)
            return

        current = self.root

        while True:
            if key == current.key:
                return 
            elif key < current.key:
                if current.left is None:
                    current.left = Node(key)
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = Node(key)
                    return
                current = current.right

    def search(self, key):
        """Return True if key is in the tree, otherwise False."""
        current = self.root

        while current is not None:
            if key == current.key:
                return True
            elif key < current.key:
                current = current.left
            else:
                current = current.right

        return False

    def delete(self, key):
        """Remove key from the tree if it is present."""
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, node, key):
        if node is None:
            return None

        if key < node.key:
            node.left = self._delete_recursive(node.left, key)
        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)
        else:
           
            if node.left is None:
                return node.right

           
            if node.right is None:
                return node.left

         
            successor = node.right
            while successor.left is not None:
                successor = successor.left

            node.key = successor.key
            node.right = self._delete_recursive(node.right, successor.key)

        return node

    def inorder(self):
        """Return all keys in ascending order."""
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)


if __name__ == "__main__":
    pass
