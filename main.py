import pandas as pd

df = pd.read_csv("sales.csv")
print(df)
print(df.dtypes)

df["customer"] = df["customer"].str.strip().str.title()
df["product"] = df["product"].str.strip().str.title()
df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
df["price"] = pd.to_numeric(df["price"], errors="coerce")
df["date"] = pd.to_datetime(df["date"])


bad = df[df["quantity"].isna() | df["price"].isna() | df.duplicated()]
print(bad)

before = len(df)
df = df.drop_duplicates()
df = df.dropna(subset=["quantity", "price"])
print(f"Dropped {before - len(df)} rows")

df["total"] = df["quantity"] * df["price"]
summary = df.groupby("product")["total"].sum().reset_index()

with pd.ExcelWriter("report.xlsx") as writer:
    bad.to_excel(writer, sheet_name="Rejected", index=False)
    summary.to_excel(writer, sheet_name="Summary", index=False)
    df.to_excel(writer, sheet_name="Clean data", index=False)