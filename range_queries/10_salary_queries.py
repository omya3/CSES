import sys
import bisect

def salary_queries():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    it = iter(input_data)

    n = int(next(it))
    q = int(next(it))

    salaries = [int(next(it)) for _ in range(n)]

    queries = [None] * q
    all_salaries = set(salaries)
    for i in range(q):
        t = next(it)
        a = int(next(it))
        b = int(next(it))
        queries[i] = (t, a, b)
        all_salaries.add(a)
        all_salaries.add(b)

    # Coordinate Compression
    coords = sorted(all_salaries)
    K = len(coords)

    bisect_left = bisect.bisect_left
    bisect_right = bisect.bisect_right

    size = K
    tree = [0] * (size + 1)

    # Track compressed indices directly to avoid bisect lookups during updates
    current_compressed = [bisect_left(coords, sal) for sal in salaries]

    # Initialize Fenwick Tree
    for comp_idx in current_compressed:
        idx = comp_idx + 1
        while idx <= size:
            tree[idx] += 1
            idx += idx & (-idx)

    out = []
    out_append = out.append

    for t, a, b in queries:
        if t == '!':
            emp_idx = a - 1
            new_sal = b
            old_comp = current_compressed[emp_idx]
            new_comp = bisect_left(coords, new_sal)

            if old_comp != new_comp:
                # Remove old salary count
                idx = old_comp + 1
                while idx <= size:
                    tree[idx] -= 1
                    idx += idx & (-idx)

                # Add new salary count
                idx = new_comp + 1
                while idx <= size:
                    tree[idx] += 1
                    idx += idx & (-idx)

                current_compressed[emp_idx] = new_comp
        else:
            l_idx = bisect_left(coords, a)
            r_idx = bisect_right(coords, b) - 1

            if l_idx <= r_idx and l_idx < K and r_idx >= 0:
                # Inline Range Query (query(r_idx) - query(l_idx - 1))
                r_i = r_idx + 1
                tot_r = 0
                while r_i > 0:
                    tot_r += tree[r_i]
                    r_i -= r_i & (-r_i)

                l_i = l_idx
                tot_l = 0
                while l_i > 0:
                    tot_l += tree[l_i]
                    l_i -= l_i & (-l_i)

                out_append(str(tot_r - tot_l))
            else:
                out_append("0")

    sys.stdout.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    salary_queries()