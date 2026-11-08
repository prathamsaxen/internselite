import pandas as pd
import numpy as np

data = {
    "age":[22,25,np.nan,28,30,22],
    "salary":[50000,54000,np.nan,58000,62000,50000],
    "city":["New York","Los Angeles","Chicago","Houston","Miami","New York"],
    "department":["HR","Engineering","HR","Engineering","HR","Engineering"]
}


# HR = 0 | Engineering = 1 
df = pd.DataFrame(data)
print(df)

print(df.head())
print(df.info())
print("Printed",df.isnull().sum())

df['age'] = df["age"].fillna(df["age"].median(),inplace=True)
df['salary'] = df["salary"].fillna(df["salary"].median(),inplace=True)

print(df)

print("Duplicates",df.duplicated().sum())
df = df.drop_duplicates()
print(df)

# Data Leakage?

from sklearn.preprocessing import LabelEncoder

encoder = LabelEncoder()
df['department_encoded'] = encoder.fit_transform(df['department'])
print(df[['department','department_encoded']])


encoded_df = pd.get_dummies(df,columns=['department'],dtype=int)
print(encoded_df)

# Standardization


from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

scaled_data = scaler.fit_transform(df[['age','salary']])

scaled_df = pd.DataFrame(scaled_data,columns=['age','salary'])
print(scaled_df.head())

# Feature Engineering 

# Date of Birth In feature i can calculate age


# Write the codebase for a dataset you have to implement both searches -
# 1. Random Search
# 2. Grid Search
