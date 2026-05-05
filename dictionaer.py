import pandas as pd

# Provided dictionary of lists
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
}

# Convert the dictionary to a DataFrame
df = pd.DataFrame(data)

# Display the original DataFrame
print("Original DataFrame:")
print(df)

# Adding a new row


# Display the DataFrame after adding a new row
print("After adding a row:\n",df)

# Modifying a row


# Display the DataFrame after modifying a row
print("After modifying a row:")
print(df)

# Deleting a row

# Display the DataFrame after deleting a row
print("After deleting a row:")
print(df)

# Adding a new column