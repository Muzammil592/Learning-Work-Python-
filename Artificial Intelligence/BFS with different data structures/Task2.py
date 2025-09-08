#Task2
from collections import deque
def bfs(graph, start, goal):
    queue = deque([start])
    
    visited = set()
    
    visited.add(start)
    levels=[]
    
    while queue:
        vertex = queue.popleft()
        current_level=[]
        print(f"Visiting: {vertex}")
        
        if vertex == goal:
            print(f"Goal {goal} found!")
            return
        
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                queue.append(neighbor) 
                visited.add(neighbor) 

    print(f"Goal {goal} not found in the graph.")

graph = {
    'A': ['B', 'F','D','E'],
    'B': ['A','F', 'J'],
    'F': ['A'],
    'D':['A','G'],
    'E': ['A','C','H','I'],
    'K': ['B','N', 'M'],
    'J':['B'],
    'G':['D'],
    'C':['E'],
    'H':['E'],
    'I': ['E','L'],
    'N': ['K'],
    'M':['K'],
    'L':['I']

}

start = 'A'
goal = 'E'

bfs(graph, start, goal)

