#Task1
from collections import deque

def bfs(graph, start):
    queue = deque([start])
    
    visited = set()

    visited.add(start)
    
    while queue:
        vertex = queue.popleft()
        print(vertex)  
        
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                queue.append(neighbor)  
                visited.add(neighbor)   

graph = {
    '0': ['1', '4'],
    '1': ['0', '3', '4'],
    '2': ['1', '3'],
    '3': ['1','4','2'],
    '4': ['0', '1','3']
}

bfs(graph, '0')  
