DNA = input()
i = 0
max_len, curr_len = 1, 1
while i < len(DNA):
    if i > 0:
        if DNA[i] == DNA[i-1]:
            curr_len += 1
            max_len = max(max_len, curr_len)
        else:
            curr_len = 1
    
    i += 1
print(max_len)
