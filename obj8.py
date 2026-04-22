import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("popular_anime.csv")

df = df.dropna(subset=['studios'])

top_studios = df['studios'].value_counts().head(10)

plt.figure(figsize=(10,6))
sns.barplot(x=top_studios.values, y=top_studios.index)
plt.title("Top 10 Studios by Anime Count")
plt.xlabel("Count")
plt.ylabel("Studio")
plt.tight_layout()
plt.show()