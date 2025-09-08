def countpaths(src, target, limit, graph):
    if src == target:
        return 1
    
    if limit <= 0:
        return 0
    
    total_paths = 0
    for neighbor in graph[src]:
        total_paths += countpaths(neighbor, target, limit - 1, graph)
    
    return total_paths

graph = {
    'A': ['B', 'F','D','E'],
    'B': ['A','K', 'J'],
    'C': ['E'],
    'D': ['A','G'],
    'E': ['A','C','H','I'],
    'F': ['A'],
    'G': ['D'],
    'H': ['E'],
    'I': ['E','L'],
    'J': ['B'],
    'K': ['B','N','M'],
    'L': ['I'],
    'M': ['K'],
    'N': ['K']

}

limit = 3 
total_paths = countpaths('A', 'G', limit, graph)
print("Total distinct paths within depth limit:", total_paths)
