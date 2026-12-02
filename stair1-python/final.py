numbers = []
while True:
    entry = input("Enter a number (or 'done' to finish): ")
    if entry == "done":
        break
    numbers.append(int(entry))
if len(numbers) == 0:
    print("No numbers entered.")
else:
    print("Total:", sum(numbers))
    print("Average:", sum(numbers) / len(numbers))
    print("Biggest:", max(numbers))
