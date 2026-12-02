import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

world_data = pd.read_csv('cleaned-world-data.csv')
print(world_data)
sns.barplot(x=world_data.head()['Country'], y=world_data.head()['GDP'])
plt.show()
import matplotlib.pyplot as plt
sns.barplot(x=world_data.head()['Country'], y=world_data.head()['Population'])
plt.show()

