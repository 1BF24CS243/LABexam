# Depth-Limited Search
def dls(x, depth, limit):
    traversal.append(x)

    if x == goal:
        return True

    if depth == limit:
        return False

    for y in graph[x]:
        if y not in visited:
            visited.add(y)
            if dls(y, depth + 1, limit):
                return True

    return False


# Iterative Deepening Search
def ids(start, goal):
    limit = 0

    while True:
        global visited, traversal

        visited = {start}
        traversal = []

        found = dls(start, 0, limit)

        print(f"Depth = {limit}")
        print("Traversal:", " ".join(traversal))

        if found:
            print("Goal found!")
            return

        # If all reachable nodes are exhausted, stop
        if len(visited) == len(graph):
            print("Failure: Goal not found.")
            return

        limit += 1


# Input the graph
print("ITERATIVE DEEPENING SEARCH")
print("=" * 40)

start = input("Enter initial node: ")
goal = input("Enter goal node: ")

graph = {}
graph[start] = []

input_queue = [start]
entered = {start}

# Enter children for each node
while input_queue:
    node = input_queue.pop(0)

    children = input(f"Enter children of {node} (0 if leaf): ").split()

    if children == ['0']:
        graph[node] = []
        continue

    graph[node] = children

    for child in children:
        if child not in entered:
            entered.add(child)
            graph[child] = []
            input_queue.append(child)


# Perform IDS
ids(start, goal)
