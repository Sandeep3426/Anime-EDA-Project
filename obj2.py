import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("popular_anime.csv")

df = df.dropna(subset=['score'])

plt.figure(figsize=(8,5))
sns.histplot(df['score'], kde=True)
plt.title("Score Distribution")
plt.xlabel("Score")
plt.tight_layout()
plt.show()