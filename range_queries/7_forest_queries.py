import sys

def forest_queries():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    n = int(input_data[0])
    q = int(input_data[1])

    # Extract the forest grid rows
    forest = input_data[2 : 2 + n]

    # Build 2D Prefix Sum array (1-indexed for convenience)
    # pref[i][j] stores the number of trees in the rectangle from (1,1) to (i,j)
    pref = [[0] * (n + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for j in range(1, n + 1):
            is_tree = 1 if forest[i - 1][j - 1] == '*' else 0
            pref[i][j] = is_tree + pref[i - 1][j] + pref[i][j - 1] - pref[i - 1][j - 1]

    # Queries start right after the forest grid
    idx = 2 + n
    out = []
    
    for _ in range(q):
        y1 = int(input_data[idx])
        x1 = int(input_data[idx+1])
        y2 = int(input_data[idx+2])
        x2 = int(input_data[idx+3])
        idx += 4

        # Answer the query in O(1) using inclusion-exclusion principle
        ans = pref[y2][x2] - pref[y1 - 1][x2] - pref[y2][x1 - 1] + pref[y1 - 1][x1 - 1]
        out.append(str(ans))

    print('\n'.join(out))

if __name__ == '__main__':
    forest_queries()