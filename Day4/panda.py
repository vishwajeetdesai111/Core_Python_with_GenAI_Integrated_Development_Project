import pandas as pd
from tabulate import tabulate

df = pd.read_csv("Emp.csv")

print(tabulate(df, headers="keys", tablefmt="grid", showindex=False))

