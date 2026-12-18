from collections import deque


class Solution:
    """
    Breadth-First Search (BFS)

    Runtime: 525ms
    Memory: 10.5 MB

    This is slow because we are running BFS for every 0 in the grid.
    """

    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        """
        Time Complexity: O((m * n)^2)
        Space Complexity: O(m * n)
        m is the number of rows in the grid.
        n is the number of columns in the grid.
        """

        for row in range(len(grid)):
            for column in range(len(grid[row])):
                if grid[row][column] == 0:
                    self.bfs(row, column, grid, deque(), set())

    
    def bfs(
        self, 
        row: int, 
        column: int, 
        grid: List[List[int]], 
        queue: deque, 
        visited: set[tuple[int, int]]
    ) -> None:
        """
        Time Complexity: O(m * n)
        Space Complexity: O(m * n)
        m is the number of rows in the grid.
        n is the number of columns in the grid.
        """

        queue.append((row, column))

        while queue:
            row, column = queue.popleft()
            
            for next_row, next_column in [
                (row - 1, column),
                (row + 1, column),
                (row, column - 1),
                (row, column + 1)
            ]:
                if (
                    (
                        next_row >= 0 and 
                        next_row < len(grid)
                    ) and
                    (
                        next_column >= 0 and 
                        next_column < len(grid[row])
                    ) and
                    (next_row, next_column) not in visited and
                    grid[next_row][next_column] != -1 and
                    grid[next_row][next_column] != 0 and
                    grid[row][column] + 1 < grid[next_row][next_column]
                ):
                    queue.append((next_row, next_column))
                    visited.add((next_row, next_column))
                    grid[next_row][next_column] = grid[row][column] + 1
