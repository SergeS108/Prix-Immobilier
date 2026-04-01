#!/usr/bin/env python
# coding: utf-8

# In[4]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score

df = pd.read_csv(r"C:\Users\abesa\OneDrive - UPEC\Bureau\UPEC EPISEN\projets\data\house_prices.csv")
df.head()


#conversion de la date
df["date"]=pd.to_datetime(df["date"])
df["year"]=df["date"].dt.year
df["month"]=df["date"].dt.month
df["day"]=df["date"].dt.day
#verifier les valeurs manquantes
df.isnull().sum()

#visualiser la relation surface_prix
sns.scatterplot(x="sqft_living", y="price", data=df)
plt.show()

#corrélation
plt.figure(figsize=(20,15))
sns.heatmap(df.select_dtypes(include=['number']).corr(), annot=True, cmap="coolwarm")
plt.show()

X = df.drop(["date","price","waterfront","condition"], axis=1)
y = df["price"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

lr = LinearRegression()
lr.fit(X_train, y_train)

y_pred_lr = lr.predict(X_test)

rf = RandomForestRegressor()
rf.fit(X_train, y_train)

y_pred_rf = rf.predict(X_test)

print("R2 LR :", r2_score(y_test, y_pred_lr))
print("RMSE LR :", np.sqrt(mean_squared_error(y_test, y_pred_lr)))

print("R2 RF :", r2_score(y_test, y_pred_rf))
print("RMSE RF :", np.sqrt(mean_squared_error(y_test, y_pred_rf)))


# In[15]:


iris = pd.read_csv(r"C:\Users\abesa\OneDrive - UPEC\Bureau\UPEC EPISEN\projets\data\iris.csv")
df.head()

sns.pairplot(iris, hue='variety')


# In[ ]:





# In[ ]:




