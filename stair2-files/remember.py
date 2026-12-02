# Add one new line to the file each time we run (append = keep old lines)
with open("memory.txt", "w") as f:
    f.write("I was run!\n")

# Now read the WHOLE file back and show everything saved so far
with open("memory.txt", "r") as f:
    print("this is read",f.read())