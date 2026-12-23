import sys

class SegmentTree:
    def __init__(self, arr):
        self.n = len(arr)
        self.tree = [0] * (4 * self.n)
        self.build(0, 0, self.n - 1, arr)

    def build(self, node, low, high, arr):
        if low == high:
            self.tree[node] = arr[low]
            return
        
        mid = low + (high - low) // 2
        left_child = 2 * node + 1
        right_child = 2 * node + 2

        self.build(left_child, low, mid, arr)
        self.build(right_child, mid + 1, high, arr)

        self.tree[node] = max(self.tree[left_child], self.tree[right_child])

    def query_and_update(self, node, low, high, x):
        # If the max rooms in this subtree is less than requested, it can't fit
        if self.tree[node] < x:
            return 0
        
        # If we reached a leaf node, we found our first hotel!
        if low == high:
            self.tree[node] -= x  # Book the rooms
            return low + 1        # Return 1-based hotel index

        mid = low + (high - low) // 2
        left_child = 2 * node + 1
        right_child = 2 * node + 2

        # Try going left first (since we want the *first* hotel)
        if self.tree[left_child] >= x:
            res = self.query_and_update(left_child, low, mid, x)
        else:
            res = self.query_and_update(right_child, mid + 1, high, x)

        # Update current node's max after the child's value changed
        self.tree[node] = max(self.tree[left_child], self.tree[right_child])
        return res

def hotel_query():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    n = int(input_data[0])
    m = int(input_data[1])

    # Hotel room capacities
    hotels = [int(x) for x in input_data[2:n+2]]
    
    # Customer group requirements
    queries = [int(x) for x in input_data[n+2:n+2+m]]

    seg_tree = SegmentTree(hotels)
    out = []

    for r in queries:
        # Find and book the hotel, getting its 1-based index (or 0 if none fit)
        ans = seg_tree.query_and_update(0, 0, n - 1, r)
        out.append(str(ans))

    print(' '.join(out))

if __name__ == "__main__":
    hotel_query()