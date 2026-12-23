import sys

input = sys.stdin.readline

n, max_weight = map(int, input().split())
std_weights = list(map(int, input().split()))
std_weights.sort()

left = 0
right = n - 1
count = 0

while left <= right:
    if std_weights[left] + std_weights[right] <= max_weight:
        left += 1
    right -= 1
    count += 1

print(count)
