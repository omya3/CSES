import sys

input = sys.stdin.readline

n, x = map(int, input().split())
nums = list(map(int, input().split()))

# Store as (value, 1-based position) so sort() orders by value natively
nums_enum = [(val, idx) for idx, val in enumerate(nums, start=1)]
nums_enum.sort()

i = 0
j = n - 1

while i < j:
    curr_sum = nums_enum[i][0] + nums_enum[j][0]
    if curr_sum == x:
        print(nums_enum[i][1], nums_enum[j][1])
        break
    elif curr_sum < x:
        i += 1
    else:
        j -= 1
else:
    print("IMPOSSIBLE")
