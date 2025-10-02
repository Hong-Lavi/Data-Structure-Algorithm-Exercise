from collections import deque

# Do Not modify
class UndiGraph:
    def __init__(self, V: list, E: list):
        self.V = V[:]
        self.neighbors = {v: [] for v in V}

        for v, w in E:
            self.neighbors[v].append(w)
            self.neighbors[w].append(v)

        for v in self.neighbors:
            self.neighbors[v].sort()

    def perform_BFT(self, start_node):

        # Write your code here
        visited = set()
        queue = deque([start_node])
        result = []
        while queue:
            node = queue.popleft()
            if node not in visited:
                visited.add(node)
                result.append(node)
                for neighbor in self.neighbors[node]:
                    if neighbor not in visited:
                        queue.append(neighbor)
        return result

    def perform_DFT(self, start_node):
        # Write your code here
        visited = set()
        stack = [start_node]
        result = []
        while stack:
            node = stack.pop()
            if node not in visited:
                visited.add(node)
                result.append(node)
                for neighbor in reversed(self.neighbors[node]):
                    if neighbor not in visited:
                        stack.append(neighbor)
        return result


# Example usage:
V = [0, 1, 2, 3, 4, 5, 6]
E = [(0, 1), (0, 2), (1, 0), (1, 3), (2, 0), (2, 4), (2, 5), (3, 1), (4,
2), (4, 6), (5, 2), (6, 4)]
graph = UndiGraph(V, E)
print("BFT Result:", graph.perform_BFT(0))
print("DFT Result:", graph.perform_DFT(0))
# Expected Output:
# BFT Result: [0, 1, 2, 3, 4, 5, 6]
# DFT Result: [0, 1, 3, 2, 4, 6, 5]
