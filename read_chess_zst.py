import pandas as pd
import os

file_path = os.path.expanduser('~/Downloads/NN/chess/lichess_db_puzzle.csv.zst')
df = pd.read_csv(file_path, compression='zstd')

# Show all columns
print(df.columns.tolist())

# Show full data without truncation
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)

# How many puzzles?
print(f"Total puzzles: {len(df)}")

# Column names
print(df.columns.tolist())

# Data types
print(df.dtypes)

print(df.head())
