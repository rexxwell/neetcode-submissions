class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False

class Solution:
    """
    Runtime: 803ms
    Memory: 15.7 MB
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
        words_present = set()

        for row in range(len(board)):
            for column in range(len(board[row])):
                self.dfs(
                    (row, column), 
                    board, 
                    set(), 
                    root, 
                    "", 
                    words_present
                )
        
        return list(words_present)
        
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
            
            curr.is_end_of_word = True

    def dfs(
        self, 
        coordinate: tuple[int, int], 
        board: List[List[str]], 
        visited: set[tuple[int, int]], 
        node: TrieNode, 
        word: str,
        words_present: set[str]
    ) -> None:
        """
        Time Complexity: O(3^L)
        Space Complexity: O(L)
        L is the length of the longest word in `words`.
        """

        if (
            (
                coordinate[0] < 0 or 
                coordinate[0] >= len(board)
            ) or
            (
                coordinate[1] < 0 or 
                coordinate[1] >= len(board[0])
            ) or
            coordinate in visited or
            board[coordinate[0]][coordinate[1]] not in node.children
        ):
            return

        character = board[coordinate[0]][coordinate[1]]
        word += character
        node = node.children[character]
        visited.add(coordinate)

        if node.is_end_of_word:
            words_present.add(word)
        
        coordinate_up = (coordinate[0] - 1, coordinate[1])
        coordinate_down = (coordinate[0] + 1, coordinate[1])
        coordinate_right = (coordinate[0], coordinate[1] + 1)
        coordinate_left = (coordinate[0], coordinate[1] - 1)
        self.dfs(
            coordinate_up,
            board,
            visited,
            node,
            word,
            words_present
        )
        self.dfs(
            coordinate_down,
            board,
            visited,
            node,
            word,
            words_present
        )
        self.dfs(
            coordinate_right,
            board,
            visited,
            node,
            word,
            words_present
        )
        self.dfs(
            coordinate_left,
            board,
            visited,
            node,
            word,
            words_present
        )
        visited.remove(coordinate)
        