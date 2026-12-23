import sys
from bisect import bisect_left

def range_interval_queries():
    # Fast I/O
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    it = iter(input_data)
    
    n = int(next(it))
    q = int(next(it))
    
    x = [int(next(it)) for _ in range(n)]
    
    queries = []
    # Collect all numbers that need to be mapped to our Y-axis (Fenwick tree)
    unique_vals = set(x)
    
    for i in range(q):
        a = int(next(it))
        b = int(next(it))
        c = int(next(it))
        d = int(next(it))
        queries.append((a, b, c, d))
        unique_vals.add(c)
        unique_vals.add(d)
        
    # Coordinate Compression: Sort to assign a rank (1 to K) to each value
    sorted_coords = sorted(list(unique_vals))
    K = len(sorted_coords)
    
    # events[i] stores queries that need to be evaluated when sweep line is at index i
    events = [[] for _ in range(n + 1)]
    
    for q_idx in range(q):
        a, b, c, d = queries[q_idx]
        
        # Compress c and d (1-indexed for Fenwick tree)
        c_comp = bisect_left(sorted_coords, c) + 1
        d_comp = bisect_left(sorted_coords, d) + 1
        
        # We only need a subtract event if a > 1 (if a == 1, subtract is 0 anyway)
        if a > 1:
            events[a - 1].append((c_comp, d_comp, -1, q_idx))
            
        # Add event at the right boundary
        events[b].append((c_comp, d_comp, 1, q_idx))
        
    # Fenwick Tree initialized to size K
    tree = [0] * (K + 1)
    
    def add(idx, val):
        while idx <= K:
            tree[idx] += val
            idx += idx & (-idx)
            
    def query(idx):
        s = 0
        while idx > 0:
            s += tree[idx]
            idx -= idx & (-idx)
        return s

    ans = [0] * q
    
    # Sweep Line: Walk from left to right through the array
    for i in range(1, n + 1):
        # 1. Register the current array value into the Fenwick Tree
        val_comp = bisect_left(sorted_coords, x[i - 1]) + 1
        add(val_comp, 1)
        
        # 2. Process any events scheduled for this index
        for c_comp, d_comp, sign, q_idx in events[i]:
            # Count values in range [c, d] using prefix sums on the Fenwick tree
            count_in_range = query(d_comp) - query(c_comp - 1)
            
            # Apply the +1 (Add Event) or -1 (Subtract Event)
            ans[q_idx] += sign * count_in_range
            
    # Print all answers
    sys.stdout.write('\n'.join(map(str, ans)) + '\n')

if __name__ == '__main__':
    range_interval_queries()