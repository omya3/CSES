import sys

# Increase recursion depth just to be safe for deep trees in Python
sys.setrecursionlimit(300000)

class SegmentTree:
    """
    A standard Recursive Segment Tree to find the minimum value in a range.
    """
    def __init__(self, n, arr):
        self.n = n
        # Allocate 4 * N for the tree array
        self.tree = [float('inf')] * (4 * n)
        self.build(0, 0, n - 1, arr)

    def build(self, node, low, high, arr):
        # Base Case: Leaf node
        if low == high:
            self.tree[node] = arr[low]
            return

        mid = low + (high - low) // 2
        left_child = 2 * node + 1
        right_child = 2 * node + 2

        # Recursively build left and right children
        self.build(left_child, low, mid, arr)
        self.build(right_child, mid + 1, high, arr)

        # Parent is the minimum of its two children
        self.tree[node] = min(self.tree[left_child], self.tree[right_child])

    def update(self, node, low, high, idx, val):
        # Base Case: Reached the exact leaf node to update
        if low == high:
            self.tree[node] = val
            return

        mid = low + (high - low) // 2
        left_child = 2 * node + 1
        right_child = 2 * node + 2

        # Decide which child to traverse into
        if idx <= mid:
            self.update(left_child, low, mid, idx, val)
        else:
            self.update(right_child, mid + 1, high, idx, val)

        # Recompute the parent's minimum on the way back up
        self.tree[node] = min(self.tree[left_child], self.tree[right_child])

    def query(self, node, low, high, q_low, q_high):
        # Case 1: Completely outside the query range (return infinity)
        if q_low > high or q_high < low:
            return float('inf')

        # Case 2: Completely inside the query range (return the precomputed minimum)
        if q_low <= low and high <= q_high:
            return self.tree[node]

        # Case 3: Partial overlap (check both children)
        mid = low + (high - low) // 2
        left_child = 2 * node + 1
        right_child = 2 * node + 2

        left_min = self.query(left_child, low, mid, q_low, q_high)
        right_min = self.query(right_child, mid + 1, high, q_low, q_high)

        return min(left_min, right_min)

def pizzeria_queries():
    # Fast I/O
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    it = iter(input_data)

    n = int(next(it))
    q = int(next(it))

    # Initial pizza prices
    p = [int(next(it)) for _ in range(n)]

    # Prepare initial arrays (0-indexed internally, but building 'i' is 1-indexed mathematically)
    arr_left = [0] * n
    arr_right = [0] * n
    for i in range(n):
        building_num = i + 1
        arr_left[i] = p[i] - building_num
        arr_right[i] = p[i] + building_num

    # Build the two independent segment trees
    left_tree = SegmentTree(n, arr_left)
    right_tree = SegmentTree(n, arr_right)

    out = []
    
    for _ in range(q):
        type = int(next(it))
        if type == 1:
            # Update Query: 1 k x (Update price at building k to x)
            k = int(next(it))
            x = int(next(it))
            idx = k - 1
            
            # Update both trees with their respective formulas
            left_tree.update(0, 0, n - 1, idx, x - k)
            right_tree.update(0, 0, n - 1, idx, x + k)
            
        else:
            # Range Query: 2 k (Find minimum cost from building k)
            k = int(next(it))
            idx = k - 1
            
            # 1. Ask left_tree for minimum (P_i - i) from building 1 to k
            min_left_val = left_tree.query(0, 0, n - 1, 0, idx)
            cost_left = min_left_val + k  # Apply +k outside the tree
            
            # 2. Ask right_tree for minimum (P_i + i) from building k to n
            min_right_val = right_tree.query(0, 0, n - 1, idx, n - 1)
            cost_right = min_right_val - k  # Apply -k outside the tree
            
            # 3. Best overall cost is the minimum of looking left vs looking right
            ans = min(cost_left, cost_right)
            out.append(str(ans))

    sys.stdout.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    pizzeria_queries()