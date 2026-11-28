class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        

    def addWord(self, word: str) -> None:
        curr = self.root

        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        
        curr.endOfWord = True
        

    def search(self, word: str) -> bool:
        def dfs(j, node):
            curr = node
            for i in range(j, len(word)):
                # check every child
                if word[i] == ".":
                    children = curr.children.values()
                    for child in children:
                        if dfs(i+1, child):
                            return True
                    return False
                
                if word[i] not in curr.children:
                    return False
                 
                curr = curr.children[word[i]]
            
            return curr.endOfWord

             
        
        return dfs(0, self.root)

        
