#Task3
from collections import deque

def bfslevelorder(graph, start):
    queue = deque([start])
    
    visited = set()
    visited.add(start)
    
    result = []

    while queue:
        level = []
        level_length = len(queue)
        
        for _ in range(level_length):
            vertex = queue.popleft()
            level.append(vertex)  
            
            for neighbor in graph[vertex]:
                if neighbor not in visited:
                    queue.append(neighbor)
                    visited.add(neighbor)
        
        result.append(level)
    
    print(f"Level order traversal: {result}")

graph = {
    1: [2, 3],
    2: [4, 5],
    3: [],
    4: [],
    5: []
}

bfslevelorder(graph, 1)
