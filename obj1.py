import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("popular_anime.csv")

top10 = df.sort_values(by='score', ascending=False).head(10)

plt.figure(figsize=(10,5))
sns.barplot(x='score', y='name', data=top10)
plt.title("Top 10 Anime by Score")
plt.show()