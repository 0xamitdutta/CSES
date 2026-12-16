N = int(input())
nums = list(map(int, input().split()))
n_sum = (N * (N+1)) // 2
nums_sum = sum(nums)

print(n_sum - nums_sum)
