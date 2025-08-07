class Node:
    def __init__(self):
        self.children = {}
        self.isEnd = False

class Trie:
    def __init__(self):
        self.root = Node()
    
    def addWord(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = Node()
            node = node.children[char]
        node.isEnd = True
    
    def searchWord(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.isEnd
    
if __name__ == '__main__':
    trie = Trie()
    trie.addWord('main')
    trie.addWord('main2')
    print(trie.searchWord('mina'))
    print(trie.searchWord('main'))
    print(trie.searchWord('aaaa'))
    print(trie.searchWord(''))
    print(trie.searchWord('main'))
    print(trie.searchWord('main2'))
    print(trie.searchWord('main22'))