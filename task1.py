class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if self.root is None:
            self.root = Node(value)
        else:
            self._insert(self.root, value)

    def _insert(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = Node(value)
            else:
                self._insert(node.left, value)
        else:
            if node.right is None:
                node.right = Node(value)
            else:
                self._insert(node.right, value)


def find_max(node):
    if node is None:
        return None

    current = node
    while current.right:
        current = current.right

    return current.value


if __name__ == "__main__":
    bst = BinarySearchTree()
    for i in [10, 5, 15, 3, 7, 12, 18]:
        bst.insert(i)

    print("Найбільше значення:", find_max(bst.root))
