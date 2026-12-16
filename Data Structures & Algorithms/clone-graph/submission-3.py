from collections import deque


"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    """
    Breadth-First Search (BFS)
    Runtime: 34ms
    Memory: 8.7 MB
    """

    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        """
        Time Complexity: O(V + 2E) = O(V + E)
        Space Complexity: O(V) auxiliary space
        V is the number of nodes in the graph.
        E is the number of undirected edges in the graph.
        """

        return self.bfs(node, {}, deque())


    def bfs(
        self, 
        node: Optional['Node'], 
        visited: dict['Node', 'Node'], 
        queue: deque
    ) -> Optional['Node']:
        """
        Time Complexity: O(V + 2E) = O(V + E)
        Space Complexity: O(V) auxiliary space
        V is the number of nodes in the graph.
        E is the number of undirected edges in the graph.
        """

        if not node:
            return None

        queue.append(node)
        
        while queue:
            curr_node = queue.popleft()

            if curr_node not in visited:
                visited[curr_node] = Node(curr_node.val)

            for node_neighbor in curr_node.neighbors:
                if node_neighbor in visited:
                    visited[curr_node].neighbors.append(visited[node_neighbor])
                else:
                    visited[node_neighbor] = Node(node_neighbor.val)
                    visited[curr_node].neighbors.append(visited[node_neighbor])
                    queue.append(node_neighbor)

        return visited[node]
