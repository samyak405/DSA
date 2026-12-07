# BST using Linked List

class Node:
    def __init__(self, value):
        self.left = None
        self.data = value
        self.right = None


class BST:
    def __init__(self):
        self.root = None
        self.cnt = 0

    def insert(self, new_node):
        if self.root is None:
            self.root = new_node
            self.cnt += 1

        else:
            temp = self.root

            while True:
                if new_node.data < temp.data:  # Left subtree
                    if temp.left is None:
                        temp.left = new_node
                        self.cnt += 1
                        return
                    else:
                        temp = temp.left

                else:  # Right subtree
                    if temp.right is None:
                        temp.right = new_node
                        self.cnt += 1
                        return
                    else:
                        temp = temp.right

    # Inorder Traversal
    def inorder(self, rt):
        if rt is None:
            return
        else:
            self.inorder(rt.left)
            print(rt.data, end=" ")
            self.inorder(rt.right)

    # Preorder Traversal
    def preorder(self, rt):
        if rt is None:
            return
        else:
            print(rt.data, end=" ")
            self.preorder(rt.left)
            self.preorder(rt.right)

    # Postorder Traversal
    def postorder(self, rt):
        if rt is None:
            return
        else:
            self.postorder(rt.left)
            self.postorder(rt.right)
            print(rt.data, end=" ")

    # Find Minimum and Maximum
    def findminmax(self):
        if self.root is None:
            print("BST is empty")
            return

        temp = self.root

        # Find Minimum
        while temp.left:
            temp = temp.left

        print("\nMin: ", temp.data)

        temp = self.root

        # Find Maximum
        while temp.right:
            temp = temp.right

        print("Max: ", temp.data)

    # Get Inorder Successor
    def get_successor(self, rt):
        temp = rt.right

        while temp.left is not None:
            temp = temp.left

        return temp

    # Delete Node
    def del_node(self, rt, val):
        if rt is None:
            return None

        if val < rt.data:
            rt.left = self.del_node(rt.left, val)

        elif val > rt.data:
            rt.right = self.del_node(rt.right, val)

        else:
            # Node has no left child
            if rt.left is None:
                self.cnt -= 1
                return rt.right

            # Node has no right child
            elif rt.right is None:
                self.cnt -= 1
                return rt.left

            # Node has both left and right children
            succ = self.get_successor(rt)
            rt.data = succ.data
            rt.right = self.del_node(rt.right, succ.data)

        return rt


# Creating BST
b1 = BST()

b1.insert(Node(100))
b1.insert(Node(10))
b1.insert(Node(450))
b1.insert(Node(0))
b1.insert(Node(65))
b1.insert(Node(300))

# Inorder
print("\nInorder:")
b1.inorder(b1.root)

# Node Count
print("\nNo of nodes:", b1.cnt)

# Preorder
print("\nPreorder:")
b1.preorder(b1.root)

# Postorder
print("\nPostorder:")
b1.postorder(b1.root)

# Minimum and Maximum
b1.findminmax()

# Delete Node
b1.root = b1.del_node(b1.root, 100)

print("\n\nAfter deleting 100:")
print("Inorder:")
b1.inorder(b1.root)

print("\nNo of nodes:", b1.cnt)