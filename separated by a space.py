# Read the input as a single line and split it into a list of strings
input_data = input().split()

# Convert the list of strings into a list of integers
heights = [int(h) for h in input_data]

# Find the maximum value in the list
tallest_player = max(heights)

# Print the result
print(tallest_player)