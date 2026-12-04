from collections import deque
from heapq import heappush, heappop 

def shortest_shortest_path(graph, source):
    """
    Params: 
      graph.....a graph represented as a dict where each key is a vertex
                and the value is a set of (vertex, weight) tuples (as in the test case)
      source....the source node
      
    Returns:
      a dict where each key is a vertex and the value is a tuple of
      (shortest path weight, shortest path number of edges). See test case for example.
    """
    res = {}
    heap = [(0, 0, source)]         
    while heap:
        weight, edges, v = heappop(heap)
        if v in res:  #already finalized
            continue
        res[v] = (weight, edges)
        for n, w in graph[v]:
            if n not in res:
                heappush(heap, (weight + w, edges + 1, n))
    return res
                        
def bfs_path(graph, source):
    """
    Returns:
      a dict where each key is a vertex and the value is the parent of 
      that vertex in the shortest path tree.
    """
    res = {source: source}
    queue = deque([source])
    while queue:
        v = queue.popleft()
        for n in graph[v]:
            if n in res:
                continue
            res[n] = v
            queue.append(n)
    del res[source] #adding and deleting since a vertex could point back to the source
    return res

    
def get_path(parents, destination):
    """
    Returns:
      The shortest path from the source node to this destination node 
      (excluding the destination node itself). See test_get_path for an example.
    """
    path = ''
    while parents.get(destination) != None:
        path = parents.get(destination) + path
        destination = parents.get(destination)
    return path
