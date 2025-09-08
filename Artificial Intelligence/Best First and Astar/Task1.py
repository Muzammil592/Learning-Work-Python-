def bestfirst(start, goal):
    nodelist = [(start, heuristic[start], 0)]  
    came_from = {start: None} 
    
    while nodelist:
        currnode = nodelist[0][0]
        currheuristic = nodelist[0][1]
        currcost = nodelist[0][2]

        for node, h, cost in nodelist:
            if h < currheuristic:
                currnode=node
                currheuristic=h
                currcost=cost

        if currnode == goal:  
            path = []
            while currnode: 
                path.insert(0, currnode)
                currnode = came_from[currnode]
            return path, currcost  
        
        i = 0
        while i < len(nodelist):
            if nodelist[i][0] == currnode:
                nodelist.pop(i)
            else:
                i += 1

        for neighbor, cost in graph[currnode]:
            if neighbor not in came_from:
                came_from[neighbor] = currnode
                new_cost = currcost + cost  
                nodelist.append((neighbor, heuristic[neighbor], new_cost))  
    
    return None, None  

graph = {
    'S': [('A', 3), ('B', 6), ('C', 7)],
    'A': [('D', 9), ('E', 8)],
    'B': [('F', 12), ('G', 14)],
    'C': [('H', 7)],
    'H': [('I', 5), ('J', 6)],
    'I': [('K', 2), ('L', 10), ('M', 2)],
    'J': [], 
    'D': [],  
    'E': [],
    'F': [],
    'G': [],
    'K': [],
    'L': [],
    'M': []
}

heuristic = {
    'S': 350, 'A': 366, 'B': 374, 'C': 329, 'H': 98, 'I': 3, 
    'J': 0, 'K': 0, 'L': 0, 'M': 0
}


start = 'S'
goal = 'I'
path, total_cost = bestfirst(start, goal)

print("Path found:", path)
print("Total cost:", total_cost)
