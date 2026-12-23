import sys

input = sys.stdin.readline

n = int(input())

nums = list(map(int, input().split()))

nums.sort()

median = nums[len(nums) // 2]
cost = 0

for i in nums:
    cost += abs(i - median)

print(cost)
