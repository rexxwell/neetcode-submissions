from collections import deque


class Solution:
    """
    Breadth-First Search (BFS)

    Runtime: 125ms
    Memory: 10.6 MB

    This is faster because we add all the 0's on the queue so we are performing BFS on every 0 on the
    grid at the same time.
    """

    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        """
        Time Complexity: O(m * n)
        Space Complexity: O(m * n)
        m is the number of rows in the grid.
        n is the number of columns in the grid.
        """

        queue = deque()

        for row in range(len(grid)):
            for column in range(len(grid[row])):
                if grid[row][column] == 0:
                    queue.append((row, column))
                    
        self.bfs(grid, queue)

    
    def bfs(
        self, 
        grid: List[List[int]], 
        queue: deque
    ) -> None:
        """
        Time Complexity: O(m * n)
        Space Complexity: O(m * n)
        m is the number of rows in the grid.
        n is the number of columns in the grid.
        """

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
                        next_column < len(grid[next_row])
                    ) and
                    grid[row][column] + 1 < grid[next_row][next_column]
                ):
                    queue.append((next_row, next_column))
                    grid[next_row][next_column] = grid[row][column] + 1
