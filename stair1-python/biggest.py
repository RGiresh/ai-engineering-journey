numbers = [4, 8, 15, 16, 23, 42, 7]

biggest_so_far = numbers[0]    # step 1: assume first is biggest

for n in numbers:              # step 2: walk through each
    if n > biggest_so_far:     # step 3: found a bigger one?
        biggest_so_far = n     # update it

print("Biggest is:", biggest_so_far)