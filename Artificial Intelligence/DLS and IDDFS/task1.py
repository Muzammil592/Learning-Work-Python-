def DLS(src, target, limit, graph):
    stack = [(src, 0)]
    
    while stack:
        node,depth =stack.pop()
        
        if node == target:
            return True
        
        if depth < limit:
            for neighbor in graph[node]:
                stack.append((neighbor, depth + 1))
    return False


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

src = 'A'
target = 'G'
limit = 3  

result = DLS(src, target, limit, graph)
print("Target found using DLS:", result)
