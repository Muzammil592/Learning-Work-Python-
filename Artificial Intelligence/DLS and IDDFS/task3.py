def DLS(src, target, limit, graph):
    stack = [(src, 0)]  
    
    while stack:
        node,depth = stack.pop()

        if node == target:
            return True
        
        if depth < limit:
            for neighbor in graph[node]:
                stack.append((neighbor, depth + 1))

    return False

def IDDFS(src, target, max_depth, graph):
    for depth in range(max_depth + 1):
        if DLS(src, target, depth, graph):
            return True
    return False

graph = {
    'A': ['B', 'F', 'D', 'E'],
    'B': ['A', 'K', 'J'],
    'C': ['E'],
    'D': ['A', 'G'],
    'E': ['A', 'C', 'H', 'I'],
    'F': ['A'],
    'G': ['D'],
    'H': ['E'],
    'I': ['E', 'L'],
    'J': ['B'],
    'K': ['B', 'N', 'M'],
    'L': ['I'],
    'M': ['K'],
    'N': ['K']
}

max_depth = 3
result = IDDFS('A', 'G', max_depth, graph)
print("Target found using IDDFS:", result)

