# # import pandas as pd
# # data = {
# #     "Area":[1000,1200,1500,1800],
# #     "Bedrooms":[2,2,3,3],
# #     "Age":[10,8,5,2],
# #     "Price":[30,35,50,65]
# # }


# # df = pd.DataFrame(data)

# # X = df[["Area","Bedrooms","Age"]]
# # y = df["Price"]

# # print("Features:")
# # print(X)
# # print("================================================")
# # print("Target:")
# # print(y)
# # print("================================================")


# # from sklearn.model_selection import train_test_split

# # X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)


# # print("Training Data:")
# # print(X_train)
# # print("================================================")
# # print("Testing Data:")
# # print(X_test)
# # print("================================================")
# # print("Training Target:")
# # print(y_train)
# # print("================================================")
# # print("Testing Target:")
# # print(y_test)
# # print("================================================")


# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt

# from sklearn.linear_model import LinearRegression
# from sklearn.model_selection import train_test_split
# from sklearn.metrics import mean_absolute_error


# data = {
#     "Hours Studied":[1,2,3,4,5,6,7,8,9,10],
#     "Score":[35,40,50,55,65,70,75,85,90,95]
# }

# df = pd.DataFrame(data)

# X = df[["Hours Studied"]]
# y = df["Score"]

# X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)

# print("Training Data:",len(X_train))
# print("Testing Data:",len(X_test))
# print("Training Target:",len(y_train))
# print("Testing Target:",len(y_test))
# print("================================================")

# model = LinearRegression()
# model.fit(X_train,y_train)
# print("Model Trained Successfully")
# print("================================================")


# predictions = model.predict(X_test)
# print("Actual Marks")
# print(y_test.values)

# print("Predicted Marks")
# print(np.round(predictions,2))


# plt.scatter(
#     X["Hours Studied"],
#     y,
#     label="Actual Data",
# )

# plt.plot(
#     X["Hours Studied"],
#     model.predict(X),
#     color="red",
#     label="Regression Line"
# )

# plt.xlabel("Hours Studied")
# plt.ylabel("Score")
# plt.title("Hours Studied vs Score")
# plt.legend()
# plt.show()

import numpy as np

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

data = {
    "Area":[
        800,1000,1200,1500,1800,2000,2200,2500,2800,3000
    ],
    "Bedrooms":[
        2,2,3,3,4,4,5,5,6,6
    ],
    "Age":[
        10,8,5,2,1,3,4,6,7,9
    ],
    "Price":[
        30,35,50,65,70,80,90,100,110,120
    ]
}

df = pd.DataFrame(data)

X = df[["Area","Bedrooms","Age"]]
y = df["Price"]

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)

print("Training Data:",len(X_train))
print("Testing Data:",len(X_test))
print("Training Target:",len(y_train))
print("Testing Target:",len(y_test))
print("================================================")

model = LinearRegression()
model.fit(X_train,y_train)
print("Model Trained Successfully")
print("================================================")

predictions = model.predict(X_test)
print("Actual Price")
print(y_test.values)
print("================================================")
print("Predicted Price")
print(np.round(predictions,2))
print("================================================")


print("Intercept:",model.intercept_)

for feature,coef in zip(X.columns,model.coef_):
    print(f"{feature}: {coef}")
    print("================================================")



# Evaluation Metrics
mae = mean_absolute_error(y_test,predictions)
mse = mean_squared_error(y_test,predictions)
r2 = r2_score(y_test,predictions)
rmse = np.sqrt(mse)

print("Mean Absolute Error:",mae)
print("Mean Squared Error:",mse)
print("R2 Score:",r2)
print("RMSE:",rmse)
print("================================================")

