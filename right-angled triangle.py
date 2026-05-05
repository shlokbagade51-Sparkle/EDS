def print_right_angled_triangle(rows):
    for i in range(1, rows + 1):
        # Print '*' i times for each row
        print("* " * i)

# Read input directly without a prompt string to match test case requirements
try:
    num_rows = int(input())
    print_right_angled_triangle(num_rows)
except EOFError:
    pass