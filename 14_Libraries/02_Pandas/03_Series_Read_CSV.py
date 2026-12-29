import pandas as pd
from pathlib import Path

# read csv file using pandas library

# path of the datasets folder (relative to this file, so it works on any computer)
DATA = Path(__file__).parent / "datasets"

# read_csv() always returns a DataFrame
# squeeze() is used to convert a one-column DataFrame to Series
# note: read_csv(..., squeeze=True) was removed in pandas 2.0 --> use .squeeze() instead


# with one column in csv file
subs = pd.read_csv(DATA / "subs.csv").squeeze()
print(subs)
print(type(subs))


# with two col in csv file
# index_col --> the column that becomes the index (labels)
kohli = pd.read_csv(DATA / "kohli_ipl.csv", index_col="match_no").squeeze()
print(kohli)
print(type(kohli))


movies = pd.read_csv(DATA / "bollywood.csv", index_col="movie").squeeze()
print(movies)
print(type(movies))
