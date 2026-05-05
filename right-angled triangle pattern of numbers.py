# Type Content here...
# Read the number of rows from the user
n = int(input())

# Outer loop for each row
for i in range(1, n + 1):
    # Inner loop to print numbers from 1 up to the current row number (i)
    for j in range(1, i + 1):
        # Print the number followed by a space
        print(j, end=" ")
    # Print a newline character to move to the next row
    print()
