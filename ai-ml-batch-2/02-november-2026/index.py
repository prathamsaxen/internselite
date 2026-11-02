# # # import pandas as pd

# # # from sklearn.model_selection import train_test_split
# # # from sklearn.linear_model import LogisticRegression
# # # from sklearn.metrics import accuracy_score

# # # data = {
# # #     "study_hours": [
# # #         1, 2, 2.5, 3, 3.5, 4, 4.5, 5.5, 6, 6.5, 7, 7.5, 8, 9
# # #     ],
# # #     "passed": [
# # #         0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1
# # #     ]
# # # }
# # # df = pd.DataFrame(data)

# # # X = df[["study_hours"]]
# # # y = df["passed"]

# # # X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42,stratify=y)

# # # model = LogisticRegression()
# # # model.fit(X_train, y_train)

# # # y_pred = model.predict(X_test)


# # # print("Model Trained Successfully")
# # # print("Predictions:",y_pred)
# # # print("Actual:",y_test)
# # # print("Accuracy:",accuracy_score(y_test, y_pred))


# # # new_student = pd.DataFrame({"study_hours":[5]})
# # # new_prediction = model.predict(new_student)
# # # probability = model.predict_proba(new_student)

# # # print("New Student Prediction:",new_prediction)
# # # print("New Student Probability:",probability)


# # from sklearn.neighbors import KNeighborsClassifier
# # from sklearn.model_selection import train_test_split
# # from sklearn.metrics import accuracy_score
# # from sklearn.preprocessing import StandardScaler
# # from sklearn.pipeline import make_pipeline

# # X = [
# #     [1,40],
# #     [2,45],
# #     [2.5,50],
# #     [3,55],
# #     [3.5,60],
# #     [4,65],
# #     [4.5,70],
# #     [5.5,75],
# #     [6,80],
# #     [6.5,85],
# #     [7,90],
# #     [7.5,95],
# #     [8,100],
# #     [9,105],
# # ]

# # y = [0,0,0,0,0,0,0,0,1,1,1,1,1,1]

# # X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42,stratify=y)

# # model = make_pipeline(StandardScaler(),KNeighborsClassifier(n_neighbors=3))
# # model.fit(X_train, y_train)

# # predictions = model.predict(X_test)

# # print("Predictions:",predictions)
# # print("Actual:",y_test)
# # print("Accuracy:",accuracy_score(y_test, predictions))

# # new_student = [[5,70]]
# # print("New Student Prediction:",model.predict(new_student))
# # print("New Student Probability:",model.predict_proba(new_student))

# from sklearn.tree import DecisionTreeClassifier
# from sklearn.ensemble import RandomForestClassifier

# X = [
#     [1,40],
#     [2,45],
#     [2.5,50],
#     [3,55],
#     [3.5,60],
#     [4,65],
#     [4.5,70],
#     [5.5,75],
#     [6,80],
#     [6.5,85],
#     [7,90],
#     [7.5,95],
#     [8,100],
#     [9,105],
# ]

# y = [0,0,0,0,0,0,0,0,1,1,1,1,1,1]

# model = RandomForestClassifier(n_estimators=100,max_depth = 4,random_state=42)
# model.fit(X,y)

# predictions = model.predict([[5,72]])

# print("Model Trained Successfully")
# print("Predictions:",predictions)
# print("Actual:",y)


# # Read about the Confusion Matrix and Accuracy Score and try to implement it.

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

data = {
    "annual_spending":[
        10,12,15,18,20,
        45,48,50,55,58,
        85,90,95,100,105
    ],
    "visits_per_month":[
        1,2,2,3,3,
        4,5,5,6,6,
        8,8,9,10,10
    ]
}

df = pd.DataFrame(data)

X = df[["annual_spending","visits_per_month"]]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

model = KMeans(n_clusters=3,random_state=42,n_init=10)
model.fit(X_scaled)

df["cluster"] = model.predict(X_scaled)

plt.scatter(df["annual_spending"],df["visits_per_month"],c=df["cluster"],cmap="viridis")
plt.xlabel("Annual Spending")
plt.ylabel("Visits Per Month")
plt.title("Customer Clustering")
plt.show()