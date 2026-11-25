import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# 1. Series
marks = pd.Series([85,90,78,92,88])
print(marks)
print(marks[2])


# 2. DataFrames
data = {
    "Name":["Aman","Riya",None,"Priya","Karan","Priya"],
    "Age":[21,22,None,23,21,23],
    "Marks":[85,90,None,92,88,92],
    "City":["Delhi","Noida",None,"Gurgaon","Noida","Gurgaon"],
}

df = pd.DataFrame(data)
print(df)
print("--------------------------------")
print(df.head())
print(df.tail())
print(df.shape)
print(df.columns)
print(df.info())
print(df.describe())


# Assignment to take input from xcel sheet
# df = pd.read_csv("data.csv")
print('--------------------------------')
print(df[["Name","Marks"]])

high_scores = df[df["Marks"] > 85]
print(high_scores)

sorted_df = df.sort_values(by="Marks", ascending=False)
print(sorted_df)


print('--------------------------------')

city_average = df.groupby("City")["Marks"].mean()
print(city_average)

print('--------------------------------')
print(df.isnull().sum())

# cleaned_df = df.dropna()
# print(cleaned_df)

df["Age"]=df["Age"].fillna(df["Age"].mean())
df["Name"]=df["Name"].fillna("Unknown")
df["Marks"]=df["Marks"].fillna(df["Marks"].mean())

print(df)

print('--------------------------------')
print(df.duplicated())
print(df)
df = df.drop_duplicates()
print(df)


print('--------------------------------')

months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
]

sales = [100,150,130,180,220,250]

# plt.plot(months, sales)
# plt.xlabel("Months")
# plt.ylabel("Sales")

# plt.show()

# plt.bar(months, sales)
# plt.xlabel("Months")
# plt.ylabel("Sales")
# plt.title("Sales Data")
# plt.show()


# autopct ?
# plt.pie(sales,labels=months,autopct="%1.1f%%")
# plt.title("Sales Data")
# plt.show()


marks = [10,15,20,25,30,35,40,45,50,55]
plt.hist(marks,bins=10)

plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

# tips = sns.load_dataset("tips")
# sns.scatterplot(x="total_bill",y="tip",data=tips)
# plt.title("Tips vs Total Bill")
# plt.show()

# coorelation = tips.corr(numeric_only=True)
# sns.heatmap(coorelation,annot=True,cmap="coolwarm")
# plt.title("Correlation Matrix")
# plt.show()