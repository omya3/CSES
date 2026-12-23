import sys

input = sys.stdin.readline

n = int(input())
nums = list(map(int, input().split()))

idx = [0] * (n + 1)

for i, j in enumerate(nums):
    idx[j] = i

rounds = 1
for i in range(2, n + 1):
    if idx[i] < idx[i - 1]:
        rounds += 1

print(rounds)
