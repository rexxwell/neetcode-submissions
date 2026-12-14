class Solution:
    """
    Depth-First Search (DFS)
    Runtime: 174ms
    Memory: 9.5 MB
    """

    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        """
        Time Complexity: O(m * n) + O(m * n) = O(m * n)
        Space Complexity: O(m * n)
        m is the len(grid), number of rows.
        n is the len(grid[0]), number of columns.
        """

        max_area = 0

        for row in range(len(grid)):
            for column in range(len(grid[row])):
                if grid[row][column] == 1:
                    area = self.dfs(row, column, grid)

                    if area > max_area:
                        max_area = area

        return max_area
        

    def dfs(self, row: int, column: int, grid: List[List[int]]) -> int:
        """
        Time Complexity: O(m * n)
        Space Complexity: O(m * n)
        m is the len(grid), number of rows.
        n is the len(grid[0]), number of columns.
        """

        if (
            (row < 0 or row >= len(grid)) or
            (column < 0 or column >= len(grid[row])) or
            grid[row][column] == 0
        ):
            return 0
        
        grid[row][column] = 0

        return (
            1 +
            self.dfs(row - 1, column, grid) +
            self.dfs(row + 1, column, grid) +
            self.dfs(row, column + 1, grid) +
            self.dfs(row, column - 1, grid)
        )
