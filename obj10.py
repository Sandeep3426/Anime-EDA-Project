import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("popular_anime.csv")

df = df.dropna(subset=['episodes'])

plt.figure(figsize=(8,5))
sns.boxplot(x=df['episodes'])
plt.title("Episode Distribution")
plt.xlabel("Episodes")
plt.tight_layout()
plt.show()