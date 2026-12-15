from collections import deque


class Solution:
    """
    Breadth-First Search (BFS)
    Runtime: 295ms
    Memory: 9.0 MB
    """

    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        """
        Time Complexity: O(m * n) + O(m * n) = O(m * n)
        Space Complexity: O(m * n)
        m is the len(grid), the number of rows.
        n is the len(grid[0]), the number of columns.
        """

        max_area = 0

        for row in range(len(grid)):
            for column in range(len(grid[row])):
                if grid[row][column] == 1:
                    max_area = max(self.bfs(row, column, grid, deque()), max_area)

        return max_area


    def bfs(self, curr_row: int, curr_column: int, grid: List[List[int]], queue: deque) -> int:
        """
        Time Complexity: O(m * n)
        Space Complexity: O(m * n)
        m is the len(grid), the number of rows.
        n is the len(grid[0]), the number of columns.
        """

        curr_area = 0
        queue.append((curr_row, curr_column))
        grid[curr_row][curr_column] = 0

        while queue:
            curr_row, curr_column = queue.popleft()
            curr_area += 1

            for next_row, next_column in [
                (curr_row - 1, curr_column), 
                (curr_row + 1, curr_column),
                (curr_row, curr_column + 1),
                (curr_row, curr_column - 1)
            ]:
                if (
                    (next_row >= 0 and next_row < len(grid)) and
                    (next_column >= 0 and next_column < len(grid[next_row])) and
                    grid[next_row][next_column] == 1
                ):
                    queue.append((next_row, next_column))
                    grid[next_row][next_column] = 0

        return curr_area
