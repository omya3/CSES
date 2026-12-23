import sys
from bisect import bisect_right

input = sys.stdin.readline

n, m = map(int, input().split())

ticket_price = list(map(int, input().split()))
customer_pay = list(map(int, input().split()))

ticket_price.sort()
parent = list(range(len(ticket_price)))


def find(x):
    root = x

    while root >= 0 and parent[root] != root:
        root = parent[root]

    while x >= 0 and parent[x] != root:
        nxt = parent[x]
        parent[x] = root
        x = nxt

    return root


out = []
for max_price in customer_pay:
    # Largest index where ticket_price[idx] <= max_price
    idx = bisect_right(ticket_price, max_price) - 1
    avail = find(idx)

    if avail == -1:
        out.append("-1")
    else:
        out.append(str(ticket_price[avail]))
        parent[avail] = avail - 1  # Mark sold by pointing to the left neighbor

sys.stdout.write("\n".join(out) + "\n")
