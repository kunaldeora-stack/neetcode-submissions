class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        edges = collections.defaultdict(list)
        ## [[1,2,1], [2,3,1], [1,4,4], [3,4,1]]
        ## 1 -> [(2,1), (4,4)]
        ## 2 -> [3,1]
        ## 3 -> [4, 1]
        for u, v, w in times:
            edges[u].append((v, w))
        
        ## create min heap to store the starting node with it initial weight 0. 
        ## apply bfs and keep calculating the time
        minHeap = [(0, k)]
        visited = set()
        t = 0

        while minHeap:
            w1, node1 = heapq.heappop(minHeap)
            if node1 in visited:
                continue
            visited.add(node1)
            t = max(t, w1)

            for n2, w2 in edges[node1]:
                if n2 not in visited:
                    heapq.heappush(minHeap, (w1 + w2, n2))
            
        
        return t if len(visited) == n else -1




        