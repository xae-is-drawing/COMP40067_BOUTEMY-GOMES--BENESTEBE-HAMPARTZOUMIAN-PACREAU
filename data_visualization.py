import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/cleared-world-data.csv")



df=df.drop(labels="Country", axis=1) #axis defines whether to drop row or column, labels defines the label of the column tp drop
print(df)



plt.figure(figsize=(12, 9)) #stops the visualizations and labels from overlapping into each other and becoming undreadable
sns.heatmap(df.corr(), cmap="coolwarm")
plt.title('Correlation matrix') 
plt.tight_layout #enables the labels to be fully readable
plt.show()

sns.scatterplot(data=df, x=(df['GDP'] / df['Population']), y='Life expectancy')
plt.xlabel('GDP per capita')
plt.show()