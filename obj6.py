import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("popular_anime.csv")

df = df.dropna(subset=['score', 'type'])

plt.figure(figsize=(8,5))
sns.boxplot(x='type', y='score', data=df)
plt.title("Score Comparison by Type")
plt.xlabel("Type")
plt.ylabel("Score")
plt.tight_layout()
plt.show()