"""Altura en aristas de un árbol binario y adaptador para ejecución local."""

from dataclasses import dataclass
import sys


def height(root):
    """Calcula la altura con DFS iterativo a partir de una raíz existente."""
    if root is None:
        return -1

    max_depth = 0
    stack = [(root, 0)]
    while stack:
        node, depth = stack.pop()
        max_depth = max(max_depth, depth)
        if node.right is not None:
            stack.append((node.right, depth + 1))
        if node.left is not None:
            stack.append((node.left, depth + 1))

    return max_depth


@dataclass
class Node:
    data: int
    left: "Node | None" = None
    right: "Node | None" = None


def build_bst(values):
    """Inserta las claves en orden e ignora las repetidas, como la plantilla."""
    root = None
    for value in values:
        new_node = Node(value)
        if root is None:
            root = new_node
            continue

        current = root
        while True:
            if value < current.data:
                if current.left is None:
                    current.left = new_node
                    break
                current = current.left
            elif value > current.data:
                if current.right is None:
                    current.right = new_node
                    break
                current = current.right
            else:
                break

    return root


def main():
    tokens = iter(map(int, sys.stdin.buffer.read().split()))
    size = next(tokens)
    root = build_bst(next(tokens) for _ in range(size))
    print(height(root))


if __name__ == "__main__":
    main()
