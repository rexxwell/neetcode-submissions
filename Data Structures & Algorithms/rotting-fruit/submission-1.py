from collections import deque


class Solution:
    """
    Breadth-First Search (BFS)
    Runtime: 27ms
    Memory: 8.0 MB
    """

    def orangesRotting(self, grid: List[List[int]]) -> int:
        """
        Time Complexity: O((m * n)^2)
        Space Complexity: O(m * n)
        m is the number of rows in the grid.
        n is the number of columns in the grid.
        """

        distance = [[float('inf')] * len(grid[0]) for _ in range(len(grid))]
        min_no_of_minutes = 0

        for row in range(len(grid)):
            for column in range(len(grid[row])):
                if grid[row][column] == 2:
                    distance[row][column] = 0
                    self.bfs(row, column, grid, deque(), distance)

        for row in range(len(distance)):
            for column in range(len(distance[row])):
                if (
                    grid[row][column] == 1 and 
                    distance[row][column] == float('inf')
                ):
                    return -1
                elif (
                    grid[row][column] == 1 and
                    distance[row][column] != float('inf')
                ):
                    min_no_of_minutes = max(
                        distance[row][column], 
                        min_no_of_minutes
                    )
        
        return min_no_of_minutes


    def bfs(
        self,
        row: int,
        column: int,
        grid: List[List[int]], 
        queue: deque,
        distance: List[List[float]]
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
                (row + 1, column),
                (row - 1, column),
                (row, column + 1),
                (row, column - 1)
            ]:
                if (
                    (next_row >= 0 and next_row < len(grid)) and
                    (
                        next_column >= 0 
                        and next_column < len(grid[next_row])
                    ) and
                    grid[next_row][next_column] == 1 and
                    distance[row][column] + 1 < distance[next_row][next_column]
                ):
                    queue.append((next_row, next_column))
                    distance[next_row][next_column] = distance[row][column] + 1
