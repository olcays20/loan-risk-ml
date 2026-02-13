import pandas as pd
import numpy as np

np.random.seed(42)

rows = 500

data = {
    "age": np.random.randint(21, 65, rows),
    "income": np.random.randint(2000, 20000, rows),
    "credit_score": np.random.randint(300, 850, rows),
    "loan_amount": np.random.randint(1000, 50000, rows),
    "debt_ratio": np.random.uniform(0.1, 0.9, rows),
    "employment_years": np.random.randint(0, 30, rows)
}

df = pd.DataFrame(data)

# Default logic (business rule based)
df["default"] = (
    (df["credit_score"] < 500) |
    (df["debt_ratio"] > 0.6) |
    (df["income"] < 4000)
).astype(int)

df.to_csv("data.csv", index=False)

print("Dataset created successfully.")