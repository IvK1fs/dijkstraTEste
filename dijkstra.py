class Dijkstra:
    def __init__(self, graph):
        self.graph = graph

    def shortest_path(self, start, end, weight='length'):
        import heapq
        queue = [(0, start, [start])]
        visited = set()
        
        while queue:
            cost, node, path = heapq.heappop(queue)
            if node in visited:
                continue
            visited.add(node)
            if node == end:
                return path  # <-- sÃ³ retorna o caminho
            for neighbor, attrs in self.graph.get(node, {}).items():
                w = attrs if isinstance(attrs, (int, float)) else attrs[weight]
                if neighbor not in visited:
                    heapq.heappush(queue, (cost + w, neighbor, path + [neighbor]))
        return None
