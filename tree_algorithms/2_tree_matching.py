import sys

if __name__=="__main__":

    input_data = sys.stdin.read().split()

    it = iter(input_data)

    n = next(it)

    adj = [ [] for _ in range(1, n+1)]

    for i in range(n-1):
        u = next(it)
        v = next(it)
        adj[u].append(v)
        adj[v].append(u)

    order = [1]
    parent = [0]*(n+1)
    visited = [False]*(n+1)
    visited[1] = True

    i = 0

    while i<len(order):
        curr = order[i]
        for neigh in adj[curr]:
            if not visited[neigh]:
                order.append(neigh)
                visited[neigh] = True
                parent[neigh] = curr
    
    matches = 0
    matched = [0]*(n+1)

    for i in range(n-1, -1, -1):
        curr = order[i]
        p = parent[curr]

        if p!=0 and not matched[curr] and not matched[p]:
            matches+=1
            matched[curr] = True
            matched[p] = True

    print(matches)