'''
print("Enter Array2:")
arr2 = np.array([list(map(int, input().split())) for i in range(3)])

'''
# Perform horizontal stacking (hstack)

import numpy as np

def main():
    # Prompting for Array 1
    print("Enter Array1:")
    arr1_elements = []
    for _ in range(3):
        # Reading 3 space-separated integers for each row
        row = list(map(int, input().split()))
        arr1_elements.append(row)
    arr1 = np.array(arr1_elements)

    # Prompting for Array 2
    print("Enter Array2:")
    arr2_elements = []
    for _ in range(3):
        row = list(map(int, input().split()))
        arr2_elements.append(row)
    arr2 = np.array(arr2_elements)

    # Horizontal Stacking
    # Stacks matrices side-by-side
    h_stack = np.hstack((arr1, arr2))
    print("Horizontal Stack:")
    print(h_stack)

    # Vertical Stacking
    # Stacks matrices one below the other
    v_stack = np.vstack((arr1, arr2))
    print("Vertical Stack:")
    print(v_stack)

if __name__ == "__main__":
    main()
