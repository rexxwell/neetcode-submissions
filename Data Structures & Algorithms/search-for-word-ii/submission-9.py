class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = ""

class Solution:
    """
    Runtime: 411ms
    Memory: 99.84 MB
    """

    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        """
        Time Complexity: O(n * L) + O(R * C * 3^L)
        Space Complexity: O(n * L) + O(L) + O(n) = O(n * L)
        n is the length of `words`.
        L is the length of the longest word in `words`.
        R is the length of `board`.
        C is the length of `board[i]` where `i` is a valid index.
        """

        root = TrieNode()
        self.addWords(root, words)
        words_present = []

        for row in range(len(board)):
            for column in range(len(board[row])):
                if board[row][column] in root.children:
                    self.dfs(
                        row,
                        column, 
                        board, 
                        root, 
                        words_present
                    )

                if not root.children:
                    return words_present
        
        return words_present
        
    def addWords(self, root: TrieNode, words: List[str]) -> None:
        """
        Time Complexity: O(n * L)
        Space Complexity: O(n * L)
        n is the length of `words`.
        L is the length of the longest word in `words`.
        """

        for word in words:
            curr = root
            for character in word:
                if character not in curr.children:
                    curr.children[character] = TrieNode()

                curr = curr.children[character]
            
            curr.word = word

    def dfs(
        self, 
        row: int,
        column: int,
        board: List[List[str]],
        node: TrieNode,
        words_present: List[str]
    ) -> None:
        """
        Time Complexity: O(3^L)
        Space Complexity: O(L)
        L is the length of the longest word in `words`.
        """

        if (
            (
                row < 0 or 
                row >= len(board)
            ) or
            (
                column < 0 or 
                column >= len(board[row])
            ) or
            board[row][column] not in node.children
        ):
            return

        character = board[row][column]
        next_node = node.children[character]

        if next_node.word:
            words_present.append(next_node.word)
            next_node.word = ""

        if next_node.children:
            board[row][column] = "#"
            self.dfs(
                row - 1,
                column,
                board,
                next_node,
                words_present
            )
            self.dfs(
                row + 1,
                column,
                board,
                next_node,
                words_present
            )
            self.dfs(
                row,
                column - 1,
                board,
                next_node,
                words_present
            )
            self.dfs(
                row,
                column + 1,
                board,
                next_node,
                words_present
            )
            board[row][column] = character

        if not next_node.word and not next_node.children:
            del node.children[character]
        