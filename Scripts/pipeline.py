import os
import pandas as pd

# Ensure results folder exists
os.makedirs("../results", exist_ok=True)

# Sample dataframe
df = pd.DataFrame({
    "id": [1, 2, 3],
    "city": ["NY", "SF", "LA"],
    "sales": [100, 180, 130]
})

# Add a computed column
df["profit_margin"] = df["sales"] * 0.2  

# Save to results
df.to_csv("../results/output.csv", index=False)
print("Pipeline executed! Output saved in results/output.csv")
