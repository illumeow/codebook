class Trie:
    def __init__(self):
        self.root = {}

    def insert(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr:
                curr[c] = {}
            curr = curr[c]
        curr['$'] = True
    
    def walk(self, word: str):
        curr = self.root
        for c in word:
            if c not in curr:
                return None
            curr = curr[c]
        return curr

    def search(self, word: str) -> bool:
        curr = self.walk(word)
        return curr is not None and '$' in curr

    def startsWith(self, prefix: str) -> bool:
        return self.walk(prefix) is not None
