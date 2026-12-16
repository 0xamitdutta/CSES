N = int(input())
while N >= 1:
    print(N)
    if N == 1:
        break
    elif N % 2 == 0:
        N = N // 2
    else:
        N = N * 3 + 1
