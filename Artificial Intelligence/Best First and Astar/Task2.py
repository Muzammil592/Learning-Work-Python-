import heapq

class GraphNode:
    def __init__(self, name, heuristic):
        self.name = name
        self.g_value = 1000
        self.h_value = heuristic
        self.f_value = 1000
        self.adjacent_nodes = []

    def add_neighbor(self, neighbor, cost):
        self.adjacent_nodes.append((neighbor, cost))

def Astar(start_node, goal_node):
    priority_queue = []
    visited_nodes = set()

    start_node.g_value = 0
    start_node.f_value = start_node.g_value + start_node.h_value
    heapq.heappush(priority_queue, (start_node.f_value, start_node))

    while priority_queue:
        _, current_node = heapq.heappop(priority_queue)

        if current_node.name == goal_node.name:
            print(f"Goal node {goal_node.name} reached.")
            return

        visited_nodes.add(current_node)

        for neighbor, cost in current_node.adjacent_nodes:
            tentative_g_value = current_node.g_value + cost
            if neighbor not in visited_nodes and tentative_g_value < neighbor.g_value:
                neighbor.g_value = tentative_g_value
                neighbor.f_value = neighbor.g_value + neighbor.h_value
                heapq.heappush(priority_queue, (neighbor.f_value, neighbor))

    print("Goal not reachable.")

startingnode = GraphNode(0, 6)
finalnode = GraphNode(5, 0)

startingnode.add_neighbor(finalnode, 1)
Astar(startingnode, finalnode)
