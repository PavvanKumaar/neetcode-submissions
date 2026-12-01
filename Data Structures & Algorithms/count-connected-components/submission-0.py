class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = [i for i in range(n)]
        rank = [1]*(n)
        def find(x):
            x = parent[x]
            while parent[x] != x:
                x = parent[x]
            return x
        def union(x1,x2):
            p1,p2 = find(x1),find(x2)
            if p1 == p2:
                return False
            if rank[p1]>rank[p2]:
                parent[p2] = p1
                rank[p1]+=rank[p2]
            else:
                parent[p1] = p2
                rank[p2]+=rank[p1]
            return True
        components = n
        for a,b in edges:
            if union(a,b):
                components-=1
        return components