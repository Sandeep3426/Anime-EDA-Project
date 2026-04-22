import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("popular_anime.csv")

df = df.dropna(subset=['score', 'scored_by'])

plt.figure(figsize=(8,5))
sns.scatterplot(x='scored_by', y='score', data=df)
plt.title("Popularity vs Score")
plt.xlabel("Users Scored")
plt.ylabel("Score")
plt.tight_layout()
plt.show()