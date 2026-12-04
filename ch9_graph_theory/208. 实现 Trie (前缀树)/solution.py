class Trie:
    def __init__(self):
        self.children = {}
        self.IsWord = False

    def insert(self, word: str) -> None:
        node = self
        for ch in word:
            if ch not in node.children:
                new_node = Trie()
                node.children[ch] = new_node
            node = node.children[ch]
        node.IsWord = True

    def search(self, word: str) -> bool:
        node = self
        for ch in word:
            if ch in node.children:
                node = node.children[ch]
            else:
                return False
        return node.IsWord

    def startsWith(self, prefix: str) -> bool:
        node = self
        for ch in prefix:
            if ch in node.children:
                node = node.children[ch]
            else:
                return False
        return True
