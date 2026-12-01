class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        visited = set()
        graph = [[] for _ in range(n)]
        for a,b in edges:
            graph[b].append(a)
            graph[a].append(b)
        q = deque()
        q.append((0,-1))
        visited.add(0)
        while q:
            node,parent = q.popleft()
            for nei in graph[node]:
                if nei in visited and nei != parent:
                    return False
                if nei not in visited:
                    q.append((nei,node))
                    visited.add(nei)
        return len(visited) == n