import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("cleaned-world-data.csv")



df=df.drop(labels="Country", axis=1) #axis defines whether to drop row or column, labels defines the label of the column tp drop
print(df)



plt.figure(figsize=(12, 9))
sns.heatmap(df.corr())
plt.title('Correlation matrix') 
plt.tight_layout()
plt.savefig('fig_correlation.png', dpi=150); plt.show()


plt.figure(figsize=(12, 4))
sns.boxplot(data=df[['Life expectancy', 'Infant mortality', 'Unemployment rate', 'Fertility Rate']])
plt.savefig('fig_boxplots.png', dpi=150); plt.show()

# Visualisation 4: relationship scatter
sns.scatterplot(data=df, x=np.log10(df['GDP'] / df['Population']), y='Life expectancy')
plt.xlabel('log10 GDP per capita'); plt.savefig('fig_gdp_life.png', dpi=150); plt.show()