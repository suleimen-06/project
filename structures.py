from collections import deque
import heapq

class BorrowQueue:
    def __init__(self):
        self.queue = deque()
    
    def enqueue(self, book):
        self.queue.append(book)
    
    def dequeue(self):
        return self.queue.popleft() if self.queue else None
    
    def size(self):
        return len(self.queue)
    
    def is_empty(self):
        return len(self.queue) == 0


class TreeNode:
    def __init__(self, book):
        self.book = book
        self.left = None
        self.right = None


class BookBST:
    def __init__(self):
        self.root = None
    
    def insert(self, book):
        if not self.root:
            self.root = TreeNode(book)
        else:
            self._insert(self.root, book)
    
    def _insert(self, node, book):
        if book.rating < node.book.rating:
            if node.left is None:
                node.left = TreeNode(book)
            else:
                self._insert(node.left, book)
        else:
            if node.right is None:
                node.right = TreeNode(book)
            else:
                self._insert(node.right, book)
    
    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result
    
    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append(node.book)
            self._inorder(node.right, result)


class TrieNode:
    def __init__(self):
        self.children = {}
        self.books = []


class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word, book):
        node = self.root
        for char in word.lower():
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        if book not in node.books:
            node.books.append(book)
    
    def search(self, prefix):
        node = self.root
        for char in prefix.lower():
            if char not in node.children:
                return []
            node = node.children[char]
        
        books = []
        self._collect(node, books)
        return books
    
    def _collect(self, node, books):
        books.extend(node.books)
        for child in node.children.values():
            self._collect(child, books)


class BookGraph:
    def __init__(self):
        self.graph = {}
    
    def add_book(self, book):
        if book.title not in self.graph:
            self.graph[book.title] = []
    
    def add_relation(self, book1, book2, relation="similar"):
        if book1.title not in self.graph:
            self.add_book(book1)
        if book2.title not in self.graph:
            self.add_book(book2)
        
        self.graph[book1.title].append((book2.title, relation))
        self.graph[book2.title].append((book1.title, relation))
    
    def get_related(self, book_title):
        return self.graph.get(book_title, [])