import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"E:\Projects\BANKING\Dataset\Banking.csv")
pd.set_option("display.max_columns", None)

#CHECKING SIZE OF DATAFRAME
print(df.shape)

#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------

#GENERATING DESCRIPTIVE STATISTICS FOR THE DATAFRAME
print(df.describe())

#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------

#Converting estimated income into category bands and plotting them in bar graph.
bins = [0, 100000, 300000, float("inf")]
labels = ["Low", "Medium","High"]

df["Income Band"] = pd.cut(df["Estimated Income"], bins=bins, labels=labels, right=False)
print(df["Income Band"].value_counts().plot(kind="bar"))
plt.xlabel("Income Band")
plt.ylabel("Values")
plt.show()

#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------

#EXAMINE THE DISTRIBUTION OF UNIQUE CATEGORIES IN REQUIRED CATEGORICAL COLUMNS
c_cols = df[["BRId","GenderId", "Amount of Credit Cards", "Nationality", "Fee Structure", "Loyalty Classification", "Properties Owned", "Risk Weighting"]].columns
for col in c_cols:
    print("----------------------------------------------------------------------------------------------")
    print(f"Value Counts for '{col}':")
    print(df[col].value_counts())


for i, predictor in enumerate(df[["BRId","GenderId", "Amount of Credit Cards", "Nationality", "Fee Structure", "Loyalty Classification", "Properties Owned", "Risk Weighting"]]):
    plt.figure(i)
    sns.countplot(data=df, x=predictor, hue="GenderId")
    plt.show()

#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------

#CORRELATION MATRIX BETWEEN NUMERIC DATA
num = ['Estimated Income', 'Superannuation Savings', 'Credit Card Balance',
       'Bank Loans', 'Bank Deposits', 'Checking Accounts', 'Saving Accounts',
       'Foreign Currency Account', 'Business Lending']


correlation_matrix = df[num].corr()
sns.heatmap(correlation_matrix, annot=True, cmap="crest")
plt.show()

#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------