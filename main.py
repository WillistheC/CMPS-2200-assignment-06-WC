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
    heap = [(0, 0, source)]            # (weight, num_edges, vertex)
    while heap:
        weight, edges, u = heappop(heap)
        if u in res:                   # already finalized with a better result
            continue
        res[u] = (weight, edges)
        for v, w in graph.get(u, ()):
            if v not in res:
                heappush(heap, (weight + w, edges + 1, v))
    return res
                        

def bfs_path(graph, source):
    """
    Returns:
      a dict where each key is a vertex and the value is the parent of 
      that vertex in the shortest path tree.
    """
    ###TODO
    pass
    
def get_path(parents, destination):
    """
    Returns:
      The shortest path from the source node to this destination node 
      (excluding the destination node itself). See test_get_path for an example.
    """
    ###TODO
    pass
