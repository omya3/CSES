import sys

class SumSegmentTree:
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (4 * n)
        self.build(0, 0, n - 1)

    def build(self, node, low, high):
        if low == high:
            # Initially, every position has 1 active element
            self.tree[node] = 1
            return
        
        mid = low + (high - low) // 2
        left_child = 2 * node + 1
        right_child = 2 * node + 2

        self.build(left_child, low, mid)
        self.build(right_child, mid + 1, high)

        # Internal node stores the sum of active elements in its range
        self.tree[node] = self.tree[left_child] + self.tree[right_child]

    def query_and_update(self, node, low, high, k):
        # If we reached a leaf node, this is our k-th active element index
        if low == high:
            self.tree[node] = 0  # Mark as removed (active count becomes 0)
            return low           # Return 0-based index in the array

        mid = low + (high - low) // 2
        left_child = 2 * node + 1
        right_child = 2 * node + 2

        # Check if the k-th active element lies in the left subtree
        if self.tree[left_child] >= k:
            res = self.query_and_update(left_child, low, mid, k)
        else:
            # Otherwise, subtract the left child's sum and go right
            res = self.query_and_update(right_child, mid + 1, high, k - self.tree[left_child])

        # Bubble up the updated sum after removing the element
        self.tree[node] = self.tree[left_child] + self.tree[right_child]
        return res

def list_removals():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    n = int(input_data[0])
    # 1-indexed original elements
    arr = [int(x) for x in input_data[1 : n + 1]]
    # 1-based removal positions
    queries = [int(x) for x in input_data[n + 1 : n + 1 + n]]

    seg_tree = SumSegmentTree(n)
    out = []

    for k in queries:
        # Find the 0-based index of the k-th remaining element and remove it
        idx = seg_tree.query_and_update(0, 0, n - 1, k)
        out.append(str(arr[idx]))

    print(' '.join(out))

if __name__ == '__main__':
    list_removals()

