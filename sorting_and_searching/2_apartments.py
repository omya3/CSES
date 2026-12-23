import sys

input = sys.stdin.readline

n, m, k = map(int, input().split())

a = list(map(int, input().split()))
b = list(map(int, input().split()))

a.sort()
b.sort()

i = n - 1
j = m - 1
num = 0

while i >= 0 and j >= 0:
    if abs(a[i] - b[j]) <= k:
        num += 1
        i -= 1
        j -= 1
    elif b[j] < a[i] - k:
        i -= 1  # Apartment too small -> skip applicant
    else:
        j -= 1  # Apartment too big -> skip apartment

print(num)
