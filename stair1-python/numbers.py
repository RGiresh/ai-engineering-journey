numbers = []                      # empty carton

while True:                       # loop forever... until we break
    entry = input("Enter a number (or 'done' to finish): ")
    if entry == "done":           # the gate: stop signal?
        break                     # jump out of the loop
    numbers.append(int(entry))    # not 'done' -> convert and store

if len(numbers) == 0:
    print("No numbers entered.")
else:
    total   = sum(numbers)
    average = total / len(numbers)
    biggest = max(numbers)
    print("Total:", total)
    print("Average:", average)
    print("Biggest:", biggest)

def total(numbers):
    return sum(numbers)

def average(numbers):
    return sum(numbers) / len(numbers)

def biggest(numbers):
    return max(numbers)

# test the machines:
my_numbers = [4, 8, 15, 16]
print("Total:", total(my_numbers))
print("Average:", average(my_numbers))
print("Biggest:", biggest(my_numbers))