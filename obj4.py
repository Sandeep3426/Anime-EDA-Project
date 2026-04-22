import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("popular_anime.csv")

plt.figure(figsize=(8,5))
sns.countplot(x='type', data=df)
plt.title("Anime Type Distribution")
plt.xlabel("Type")
plt.tight_layout()
plt.show()