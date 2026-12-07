class Solution:
    """
    Depth-First Search (DFS)
    Runtime: 51ms
    Memory: 8.4 MB
    """

    def numIslands(self, grid: List[List[str]]) -> int:
        """
        Time Complexity: O(M * N + M * N) = O(M * N)
        Space Complexity: O(M * N)
        M is the number of rows of the grid.
        N is the number of columns of the grid.
        """
        no_of_islands = 0

        for row in range(len(grid)):
            for column in range(len(grid[row])):
                if grid[row][column] == "1":
                    self.dfs(
                        row,
                        column,
                        grid
                    )
                    no_of_islands += 1

        return no_of_islands

    
    def dfs(
        self, 
        row: int, 
        column: int, 
        grid: List[List[str]]
    ) -> None:
        """
        Time Complexity: O(M * N)
        Space Complexity: O(M * N)
        M is the number of rows of the grid.
        N is the number of columns of the grid.
        """

        if (
            (row < 0 or row >= len(grid)) or
            (column < 0 or column >= len(grid[row])) or
            grid[row][column] == "0"
        ):
            return

        grid[row][column] = "0"
        self.dfs(
            row - 1,
            column,
            grid
        )
        self.dfs(
            row + 1,
            column,
            grid
        )
        self.dfs(
            row,
            column + 1,
            grid
        )
        self.dfs(
            row,
            column - 1,
            grid
        )