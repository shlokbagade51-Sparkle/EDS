# Read the first line of input and split it into a list of integers
try:
    elements = list(map(int, input().split()))
    
    # Read the key element to be searched
    key = int(input())
    
    found = False
    
    # Linear search: iterate through the list using indices
    for i in range(len(elements)):
        if elements[i] == key:
            print(i)
            found = True
            break # Exit loop once the first occurrence is found
            
    # If the element was not found after checking the whole list
    if not found:
        print("Not found")
        
except EOFError:
    pass