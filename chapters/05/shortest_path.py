import heapq

GRAPH = {
    "A": {"B": 10, "E": 20},
    "B": {"A": 10, "C": 10, "E": 30},
    "C": {"B": 10, "D": 5},
    "D": {"C": 5, "E": 15},
    "E": {"A": 20, "B": 30, "D": 15},
}

def shortest_path(graph, source, destination):
    queue = [(0, source, [source])]
    distances = {source: 0}

    while queue:
        cost, node, path = heapq.heappop(queue)

        if cost > distances.get(node, float("inf")):
            continue

        if node == destination:
            return cost, path

        for neighbor, weight in graph[node].items():
            new_cost = cost + weight

            if new_cost < distances.get(
                neighbor, float("inf")
            ):
                distances[neighbor] = new_cost

                heapq.heappush(
                    queue,
                    (new_cost, neighbor, path + [neighbor]),
                )

    return None, []

cost, path = shortest_path(GRAPH, "A", "D")

print("Path:", " -> ".join(path))
print("Cost:", cost)

# Simulate failure of the B-C link.
del GRAPH["B"]["C"]
del GRAPH["C"]["B"]

cost, path = shortest_path(GRAPH, "A", "D")

print("After link failure:")
print("Path:", " -> ".join(path))
print("Cost:", cost)
