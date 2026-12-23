import sys

input = sys.stdin.readline

n = int(input())

entry = []
exit_times = []

for _ in range(n):
    a, b = map(int, input().split())
    entry.append(a)
    exit_times.append(b)

max_count = 0
count = 0
i = 0
j = 0

entry.sort()
exit_times.sort()

while i < n:
    if entry[i] < exit_times[j]:
        count += 1
        max_count = max(max_count, count)
        i += 1
    else:
        count -= 1
        j += 1

print(max_count)
