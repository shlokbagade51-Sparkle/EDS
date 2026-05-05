'''import numpy as np

# Take user input for the start, stop, and step of the sequence
start = int(input())
stop = int(input())
step = int(input())
'''
# Generate the sequence using np.arange()

# Print the generated sequence
import numpy as np

# 1. Take inputs from the user and convert them to integers
start = int(input())
stop = int(input())
step = int(input())

# 2. Generate the sequence using numpy.arange
# arange(start, stop, step) includes 'start' and ends before 'stop'
sequence = np.arange(start, stop, step)

# 3. Print the generated sequence
print(sequence)