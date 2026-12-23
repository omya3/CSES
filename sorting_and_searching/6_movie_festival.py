import sys

input = sys.stdin.readline

n = int(input())

movie_times = []

for i in range(n):
    movie_times.append(list(map(int, input().split())))

movie_times.sort(key = lambda x: x[1])

count = 0
last_end = 0

for i in range(n):
    if movie_times[i][0] >= last_end:
        count += 1
        last_end = movie_times[i][1]

print(count)