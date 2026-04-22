import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("popular_anime.csv")

df = df.dropna(subset=['episodes', 'score'])

plt.figure(figsize=(8,5))
sns.scatterplot(x='episodes', y='score', data=df)
plt.title("Episodes vs Score")
plt.xlabel("Episodes")
plt.ylabel("Score")
plt.tight_layout()
plt.show()