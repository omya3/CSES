import sys

input = sys.stdin.readline

n = int(input())
nums = list(map(int, input().split()))

sub_sum = nums[0]
max_sum = nums[0]

for i in range(1, n):
    x = nums[i]
    sub_sum = max(x, sub_sum+x)

    max_sum = max(max_sum, sub_sum)

print(max_sum)