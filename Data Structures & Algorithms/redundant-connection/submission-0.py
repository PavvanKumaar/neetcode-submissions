class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        parents = [i for i in range(len(edges)+1)]
        rank = [1]*(len(edges)+1)
        def find(x):
            x = parents[x]
            while parents[x] != x:
                x = parents[x]
            return parents[x]
        def union(n1,n2):
            p1,p2 = find(n1),find(n2)
            if p1 == p2:
                return False
            if rank[p1]>rank[p2]:
                parents[p2] = p1
                rank[p1]+=rank[p2]
            else:
                parents[p1] = p2
                rank[p2] = p2
            return True
        for a,b in edges:
            if not union(a,b):
                return [a,b]