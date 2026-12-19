import psycopg2
from config import config
from abc import ABC, abstractmethod
import hashlib
import logging
logger = logging.getLogger(__name__)


def singleton(class_):
    instances = {}
    def getinstance(*args,**kwargs):
        if class_ not in instances:
            instances[class_] = class_(*args,**kwargs)
        return instances[class_]
    return getinstance

@singleton
class playerStats():
    health = 0
    speed = 5
    strength = 0

    # mana = 0

    def __init__(self, **kwargs):
        super().__init__(**kwargs)


    # Binary Search Tree implementation of stat modifiers
    class Node:
        def __init__(self, key):
            self.value = key
            self.left = None
            self.right = None
            # deciding not to include a parent node attribute, to keep 
            #   the tree as a true BST, and to limit size complexity
            #   slightly. The only performance detriment this may cause
            #   would occur when deleting nodes.


    def search(root, key):
        curr = root
        curr.value = root.value
        while curr.value != key:
            
            if curr.value > key:
                curr = curr.left
            elif curr.value < key:
                curr = curr.right
            else: # elif curr.value == key:
                if curr == None:
                    print(f"{key} does not exist in the tree")
                    return None
                else: #curr.value == key:
                    #not sure if this is possible, because of while condition
                    pass

        print(f"{key} exists in tree. Matter of fact, here it is: {curr}")
        return curr

    def reorder_tree(root):
        # inorder()
        # delete all nodes
        # create new nodes and children based on 'inorder'
        pass

    def get_successor(curr):
        pass

    def del_node(root, key):
        pass

    def insert(root, key):
        curr = root
        curr.value = root.value
        while curr.value != key:
            
            if curr.value > key:
                if curr.left == None:
                    curr.left = Node(key)
                    return curr.left
                else:
                    curr = curr.left
            elif curr.value < key:
                if curr.right == None:
                    curr.right = Node(key)
                    return curr.right
                else:
                    curr = curr.right
            else: # elif curr.value == key or curr.value == None
                if curr == None:
                    print(f"{key} does not exist in the tree")
                    return None
                else: #curr.value == key:
                    #not sure if this is possible, because of while condition
                    pass

        print(f"{key} exists in tree. Matter of fact, here it is: {curr}")
        return curr 

    def inorder(root):
        if root is not None:
            inorder(root.left)
            print(root.key, end=" ")
            inorder(root.right)