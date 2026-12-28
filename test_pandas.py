import pandas as pd

# Check the installed version
print("Pandas version:", pd.__version__)

# Create a sample DataFrame
data = {
    "Name": ["Aarav", "Priya", "Rohan"],
    "City": ["Mumbai", "Pune", "Delhi"],
    "Score": [88, 92, 79]
}

df = pd.DataFrame(data)
print("\nSample DataFrame:")
print(df)
