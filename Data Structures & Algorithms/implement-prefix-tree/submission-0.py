class TrieNode:
    def __init__(self):
        self.children = [None] * 26   # one slot per letter, a to z
        self.isEndOfWord = False      


class PrefixTree:
    def __init__(self):
        self.root = TrieNode()       

    def insert(self, word: str) -> None:
        curr = self.root
        for c in word:
            index = ord(c) - ord('a')          
            if curr.children[index] is None:   
                curr.children[index] = TrieNode()
            curr = curr.children[index]        
        curr.isEndOfWord = True                # mark the last letter

    def _walk(self, text: str):
        
        curr = self.root
        for c in text:
            index = ord(c) - ord('a')
            if curr.children[index] is None:   # path breaks here
                return None
            curr = curr.children[index]
        return curr

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.isEndOfWord  # must be a full word

    def startsWith(self, prefix: str) -> bool:
        return self._walk(prefix) is not None         