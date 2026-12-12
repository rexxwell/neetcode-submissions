from collections import deque

class Solution:
    """
    Breadth-First Search (BFS)
    Runtime: 51ms
    Memory: 8.2 MB
    """

    def numIslands(self, grid: List[List[str]]) -> int:
        """
        Time Complexity: O(m * n) + O(m * n) = O(m * n)
        Space Complexity: O(m * n)
        m = len(grid), number of rows
        n = len(grid[0]), number of columns
        """

        no_of_islands = 0

        for row in range(len(grid)):
            for column in range(len(grid[row])):
                if grid[row][column] == "1":
                    self.bfs(
                        row,
                        column,
                        grid,
                        deque()
                    )
                    no_of_islands += 1

        return no_of_islands

    
    def bfs(
        self, 
        curr_row: int, 
        curr_column: int, 
        grid: List[List[str]],
        queue: deque
    ) -> None:
        """
        Time Complexity: O(m * n)
        Space Complexity: O(m * n)
        m = len(grid), number of rows
        n = len(grid[0]), number of columns
        """

        grid[curr_row][curr_column] = "0"
        queue.append((curr_row, curr_column))

        while queue:
            curr_row, curr_column = queue.popleft()
            
            for next_row, next_column in [
                (curr_row - 1, curr_column), 
                (curr_row + 1, curr_column),
                (curr_row, curr_column + 1),
                (curr_row, curr_column - 1)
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
                    grid[next_row][next_column] == "1"
                ):
                    grid[next_row][next_column] = "0"
                    queue.append((next_row, next_column))
