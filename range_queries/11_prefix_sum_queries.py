import sys

class SegmentTree:
    def __init__(self, arr):
        self.n = len(arr)
        # Each node will store (sum, pref)
        self.tree_sum = [0] * (4 * self.n)
        self.tree_pref = [0] * (4 * self.n)
        self.build(0, 0, self.n - 1, arr)

    def build(self, node, low, high, arr):
        if low == high:
            val = arr[low]
            self.tree_sum[node] = val
            # Empty prefixes with sum 0 are allowed, so pref is at least 0
            self.tree_pref[node] = max(0, val)
            return

        mid = low + (high - low) // 2
        left = 2 * node + 1
        right = 2 * node + 2

        self.build(left, low, mid, arr)
        self.build(right, mid + 1, high, arr)

        # Merge step using our custom node attributes
        self.tree_sum[node] = self.tree_sum[left] + self.tree_sum[right]
        self.tree_pref[node] = max(0, self.tree_pref[left], self.tree_sum[left] + self.tree_pref[right])

    def update(self, node, low, high, idx, val):
        if low == high:
            self.tree_sum[node] = val
            self.tree_pref[node] = max(0, val)
            return

        mid = low + (high - low) // 2
        left = 2 * node + 1
        right = 2 * node + 2

        if idx <= mid:
            self.update(left, low, mid, idx, val)
        else:
            self.update(right, mid + 1, high, idx, val)

        # Recompute parent attributes on the way back up
        self.tree_sum[node] = self.tree_sum[left] + self.tree_sum[right]
        self.tree_pref[node] = max(0, self.tree_pref[left], self.tree_sum[left] + self.tree_pref[right])

    def query(self, node, low, high, q_low, q_high):
        # Returns a tuple: (total_sum, max_prefix_sum) for the overlap range
        if q_low > high or q_high < low:
            return 0, 0
        
        if q_low <= low and high <= q_high:
            return self.tree_sum[node], self.tree_pref[node]

        mid = low + (high - low) // 2
        left = 2 * node + 1
        right = 2 * node + 2

        left_sum, left_pref = self.query(left, low, mid, q_low, q_high)
        right_sum, right_pref = self.query(right, mid + 1, high, q_low, q_high)

        # If the query range only partially overlaps on one side, handle gracefully
        if q_low > mid:
            return right_sum, right_pref
        if q_high <= mid:
            return left_sum, left_pref

        res_sum = left_sum + right_sum
        res_pref = max(0, left_pref, left_sum + right_pref)
        return res_sum, res_pref

def prefix_sum_queries():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    it = iter(input_data)

    n = int(next(it))
    q = int(next(it))

    arr = [int(next(it)) for _ in range(n)]
    seg_tree = SegmentTree(arr)

    out = []
    for _ in range(q]:
        t = int(next(it))
        a = int(next(it))
        b = int(next(it))

        if t == 1:
            # Type 1: Update value at position k (1-indexed) to u
            k = a
            u = b
            seg_tree.update(0, 0, n - 1, k - 1, u)
        else:
            # Type 2: Find max prefix sum in range [a, b] (1-indexed)
            l = a - 1
            r = b - 1
            _, max_pref = seg_tree.query(0, 0, n - 1, l, r)
            out.append(str(max_pref))

    sys.stdout.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    prefix_sum_queries()