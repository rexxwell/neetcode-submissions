"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    """
    Depth-First Search (DFS)
    Runtime: 34ms
    Memory: 8.5 MB
    """

    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        """
        Time Complexity: O(V + 2E) = O(V + E)
        Space Complexity: O(V) auxiliary space
        V is the number of nodes in the graph.
        E is the number of undirected edges in the graph.
        """

        return self.dfs(node, {})

    
    def dfs(
        self, 
        node: Optional['Node'], 
        visited: dict['Node', 'Node']
    ) -> Optional['Node']:
        """
        Time Complexity: O(V + 2E) = O(V + E)
        Space Complexity: O(V) auxiliary space
        V is the number of nodes in the graph.
        E is the number of undirected edges in the graph.
        """

        if not node:
            return None

        
        if node not in visited:
            visited[node] = Node(node.val)
        
        new_node = visited[node]

        for node_neighbor in node.neighbors:
            if node_neighbor not in visited:
                visited[node_neighbor] = Node(node_neighbor.val)
                new_node.neighbors.append(visited[node_neighbor])
                self.dfs(node_neighbor, visited)
            else:
                new_node.neighbors.append(visited[node_neighbor])

        return visited[node]
        