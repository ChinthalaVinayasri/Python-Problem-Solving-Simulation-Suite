import heapq


def find_safe_route(graph, start, end, blocked_nodes):
    blocked = set(blocked_nodes)
    n = len(graph)

    if start in blocked or end in blocked:
        return [], -1

    distances = [float("inf")] * n
    previous = [-1] * n

    distances[start] = 0

    heap = [(0, start)]

    while heap:
        dist, node = heapq.heappop(heap)

        if dist > distances[node]:
            continue

        if node == end:
            break

        for next_node, time_taken in enumerate(graph[node]):
            if time_taken == 0 or next_node in blocked:
                continue

            new_dist = dist + time_taken

            if new_dist < distances[next_node]:
                distances[next_node] = new_dist
                previous[next_node] = node

                heapq.heappush(heap, (new_dist, next_node))

    if distances[end] == float("inf"):
        return [], -1

    path = []
    current = end

    while current != -1:
        path.append(current)
        current = previous[current]

    path.reverse()

    return path, distances[end]


def main():
    n = int(input("Enter number of nodes: "))

    print("\nEnter adjacency matrix row by row:")
    graph = []

    for i in range(n):
        row = list(map(int, input(f"Row {i}: ").split()))
        graph.append(row)

    start = int(input("\nEnter start node: "))
    end = int(input("Enter end node: "))

    blocked_input = input(
        "Enter blocked nodes separated by spaces (leave blank if none): "
    )

    if blocked_input.strip() == "":
        blocked_nodes = []
    else:
        blocked_nodes = list(map(int, blocked_input.split()))

    path, total_time = find_safe_route(
        graph,
        start,
        end,
        blocked_nodes,
    )

    if total_time == -1:
        print("\nNo safe path exists.")
    else:
        print("\nShortest Safe Path:", path)
        print("Total Time:", total_time)


if __name__ == "__main__":
    main()
