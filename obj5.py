import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("popular_anime.csv")

df = df.dropna(subset=['rating'])

plt.figure(figsize=(10,6))
sns.countplot(y='rating', data=df, order=df['rating'].value_counts().index)
plt.title("Rating Category Distribution")
plt.xlabel("Count")
plt.ylabel("Rating")
plt.tight_layout()
plt.show()