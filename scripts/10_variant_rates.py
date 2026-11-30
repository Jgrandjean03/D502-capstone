import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("postgresql+psycopg:///ai4i")

query = """
SELECT type,
       COUNT(*) AS rows,
       SUM(machine_failure) AS failures
FROM ai4i
GROUP BY type
"""
df = pd.read_sql(query, engine)

df["failures"] = df["failures"].astype(int)
df["rate"] = df["failures"] / df["rows"]
df = df.set_index("type").loc[["L", "M", "H"]].reset_index()

print(df)
df.to_csv("outputs/10_variant_rates.csv", index=False)
