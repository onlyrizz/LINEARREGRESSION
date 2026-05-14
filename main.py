import pandas as pd
import numpy as np

np.random.seed(42)

coffee_cups = np.random.randint(1, 9, 60)

energy_score = coffee_cups * 12 + np.random.randint(-5, 6, 60)

df = pd.DataFrame({
    'Coffee_Cups': coffee_cups,         
    'Energy_Level_Score': energy_score   
})

df.to_csv("coffee_energy.csv", index=False)
df.head()
