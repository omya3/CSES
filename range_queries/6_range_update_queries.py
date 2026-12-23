import sys

class Fenwick:
    def __init__(self, arr):
        self.n = len(arr)
        self.tree = [0] * (self.n + 1)
        self.build_tree(arr)

    def build_tree(self, arr):
        for i in range(1, self.n + 1):
            self.tree[i] += arr[i - 1]
            next_idx = i + (i & (-i))
            if next_idx <= self.n:
                self.tree[next_idx] += self.tree[i]

    def update_tree(self, index, delta):
        """
        Adds 'delta' to the element at index (0-indexed).
        """
        index = index + 1
        while index <= self.n:
            self.tree[index] += delta
            index += index & -index

    def update_tree_range(self, low, high, delta):
        """
        Adds 'delta' to the range [low, high] (0-indexed).
        """
        self.update_tree(low, delta)
        self.update_tree(high + 1, -delta)
    
    def query_prefix(self, index):
        """
        Returns the point value at index (0-indexed) using the difference array.
        """
        index = index + 1
        total_sum = 0
        while index > 0:
            total_sum += self.tree[index]
            index = index - (index & (-index))
        return total_sum

    def query_range(self, low, high):
        if low > high or low < 0 or high >= self.n:
            return 0
        if low == 0:
            return self.query_prefix(high)
        return self.query_prefix(high) - self.query_prefix(low - 1)
    
if __name__ == "__main__":
    input_data = sys.stdin.read().split()
    if not input_data:
        sys.exit(0)

    n = int(input_data[0])
    q = int(input_data[1])

    idx = 2
    nums = [int(x) for x in input_data[idx:idx+n]]
    idx += n

    # Initialize Fenwick tree with the difference array
    diff = [0] * n
    if n > 0:
        diff[0] = nums[0]
        for j in range(1, n):
            diff[j] = nums[j] - nums[j - 1]

    f_tree = Fenwick(diff)
    out = []

    for _ in range(q):
        case = int(input_data[idx])
        idx += 1

        if case == 1:
            # Type 1: Update range [a, b] with val
            a = int(input_data[idx]) - 1
            b = int(input_data[idx+1]) - 1
            val = int(input_data[idx+2])
            f_tree.update_tree_range(a, b, val)
            idx += 3
        elif case == 2:
            # Type 2: Point query at k
            k = int(input_data[idx]) - 1
            ans = f_tree.query_prefix(k)
            out.append(str(ans))
            idx += 1

    sys.stdout.write('\n'.join(out) + '\n')