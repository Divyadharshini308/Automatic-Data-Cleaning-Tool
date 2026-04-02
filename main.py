import pandas as pd
import matplotlib.pyplot as plt

# load data
file_name = input("Enter CSV file name: ")

try:
    df = pd.read_csv(file_name)
except FileNotFoundError:
    print("File not found! Please check file name.")
    exit()

print("Data loaded successfully")

original_rows = len(df)
missing_before = df.isnull().sum()
duplicates_before = df.duplicated().sum()

# remove duplicates
df = df.drop_duplicates()

# automatic cleaning
for col in df.columns:
    if df[col].dtype == "float64" or df[col].dtype == "int64":
        df[col] = df[col].fillna(df[col].mean())
    else:
        df[col].fillna("Unknown", inplace=True)


cleaned_rows = len(df)
missing_after = df.isnull().sum()
duplicates_after = df.duplicated().sum()

mean_values = df.mean(numeric_only=True)
max_values = df.max(numeric_only=True)
min_values = df.min(numeric_only=True)


# analysis
num_cols = df.select_dtypes(include=['int64', 'float64']).columns

if len(num_cols) > 0:
    print("Average:", df[num_cols[0]].mean())


# visualization
x_col = df.columns[0]
num_cols = df.select_dtypes(include=['int64', 'float64']).columns

if len(num_cols) > 0:
    y_col = num_cols[0]

    plt.figure(figsize=(10, 6))
    plt.bar(df[x_col], df[y_col], color='skyblue', edgecolor='black')

    plt.xlabel(x_col)
    plt.ylabel(y_col)
    plt.title("Data Visualization")

    plt.xticks(rotation=45)
    plt.grid(axis='y', linestyle='--', alpha=0.7)

    plt.tight_layout()
    plt.show()

# save cleaned data
df.to_csv("cleaned_data.csv", index=False)

# generate report
with open("report.txt", "w") as f:
    f.write("DATA CLEANING REPORT\n")
    f.write("=====================\n\n")
    
    f.write("1. DATASET OVERVIEW\n")
    f.write(f"Original Rows: {original_rows}\n")
    f.write(f"Cleaned Rows: {cleaned_rows}\n\n")
    
    f.write("2. DUPLICATES\n")
    f.write(f"Duplicates Before: {duplicates_before}\n")
    f.write(f"Duplicates After: {duplicates_after}\n\n")
    
    f.write("3. MISSING VALUES (BEFORE CLEANING)\n")
    f.write(str(missing_before) + "\n\n")
    
    f.write("4. MISSING VALUES (AFTER CLEANING)\n")
    f.write(str(missing_after) + "\n\n")
    
    f.write("5. STATISTICS\n")
    f.write("Mean:\n")
    f.write(str(mean_values) + "\n\n")
    
    f.write("Max:\n")
    f.write(str(max_values) + "\n\n")
    
    f.write("Min:\n")
    f.write(str(min_values) + "\n\n")
    
    f.write("Cleaning completed successfully\n")