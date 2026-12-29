import pandas as pd
from pathlib import Path

# series methods --> are used to perform the operations on series object

DATA = Path(__file__).parent / "datasets"

subs = pd.read_csv(DATA / "subs.csv").squeeze()
movies = pd.read_csv(DATA / "bollywood.csv", index_col="movie").squeeze()

print("series methods")

# head() --> returns the first 5 rows of the series object
print(subs.head())

# tail() --> returns the last 5 rows of the series object
print(subs.tail())

print(subs.head(3))   # first 3 rows

print(subs.tail(3))   # last 3 rows


# sample() --> returns random rows from the series object
print(movies.sample(3))  # returns random 3 rows from the series object
