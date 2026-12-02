
class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None


def findWords(board, words):
    root = TrieNode()

    # Build Trie
    for word in words:
        node = root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.word = word

    m = len(board)
    n = len(board[0])
    result = set()

    def dfs(i, j, node):
        ch = board[i][j]

        if ch not in node.children:
            return

        node = node.children[ch]

        if node.word:
            result.add(node.word)

        board[i][j] = '#'

        for dx, dy in [(0,1), (0,-1), (1,0), (-1,0)]:
            x = i + dx
            y = j + dy

            if 0 <= x < m and 0 <= y < n:
                if board[x][y] != '#':
                    dfs(x, y, node)

        board[i][j] = ch

    for i in range(m):
        for j in range(n):
            dfs(i, j, root)

    return sorted(result)


board = [
    ["o","a","a","n"],
    ["e","t","a","e"],
    ["i","h","k","r"],
    ["i","f","l","v"]
]

words = ["oath", "pea", "eat", "rain"]

print(findWords(board, words))
