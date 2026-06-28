#  CREDIT RISK / DEFAULT PREDICTION

import numpy as np
import pandas as pd

data = pd.read_csv(r"D:\creditt.csv",encoding='latin1')
pd.set_option('future.no_silent_downcasting',True)

# 51000,12
# print(data.info())

# print(data.columns)  #'Transaction_ID', 'User_ID', Transaction_Amount, 'Transaction_Type',
                       #Time_of_Transaction, Device_Used, Location,
                       #'Previous_Fraudulent_Transactions', 'Account_Age',
                       #'Number_of_Transactions_Last_24H', Payment_Method, 'Fraudulent'
# print(data.columns.duplicated().sum())  # how much columns are same (for check)
data = data.loc[:,~data.columns.duplicated()]
data = data.drop_duplicates().reset_index(drop=True)

coll = ['Transaction_ID','User_ID']
data = data.drop(columns=coll)


# # 01.
# data['Transaction_ID'] = data['Transaction_ID'].replace(['NULL','ERROR','N/A','UNKNOWN'],np.nan)
# data['Transaction_ID'] = data['Transaction_ID'].astype('object')
# # print(data['Transaction_ID'].value_counts())

# 02.
# data['User_ID'] = pd.to_numeric(data['User_ID'],errors='coerce')
# data['User_ID'] = data['User_ID'].astype('int16')
# print(data['User_ID'].info())

# 03.
# print(data['Transaction_Amount'].info())
# print(data['Transaction_Amount'].isnull().sum())  # 2520
data['Transaction_Amount'] = pd.to_numeric(data['Transaction_Amount'],errors='coerce')
data['Transaction_Amount'] = data['Transaction_Amount'].fillna(data['Transaction_Amount'].mean()).round(2).astype('float16')

Q1 = data['Transaction_Amount'].quantile(0.25)
Q3 = data['Transaction_Amount'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data['Transaction_Amount'] = data['Transaction_Amount'].clip(lower,upper)
data['Transaction_Amount'] = data['Transaction_Amount'].astype('float16')

#04.
data['Transaction_Type'] = data['Transaction_Type'].replace(['N/A','ERROR','NULL','UNKNOWN'],np.nan)
data['Transaction_Type'] = data['Transaction_Type'].astype('category')
# print(data['Transaction_Type'].value_counts())


# 05.
# print(data['Time_of_Transaction'].head(10))
data['Time_of_Transaction'] = pd.to_numeric(data['Time_of_Transaction'],errors='coerce')
data['Time_of_Transaction'] = data['Time_of_Transaction'].fillna(data['Time_of_Transaction'].median()).round(0).astype('int16')
data['Time_of_Transaction'] = data['Time_of_Transaction'].astype('int16')
Q1 = data['Time_of_Transaction'].quantile(0.25)
Q3 = data['Time_of_Transaction'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data['Time_of_Transaction'] = data['Time_of_Transaction'].clip(lower,upper)


# 06.
# print(data['Device_Used'].isnull().sum())   #2473
data['Device_Used'] = data['Device_Used'].replace(['NULL','ERROR','UNKNOWN','N/A'],np.nan)
data['Device_Used'] = data['Device_Used'].ffill().astype('category')
data['Device_Used'] = data['Device_Used'].bfill().astype('category')
data['Device_Used'] = data['Device_Used'].astype('category')

#07.
# print(data['Location'].value_counts()) #Miami ,San Francisco 
data['Location'] = data['Location'].replace(['NULL','ERROR','UNKNOWN','N/A'],np.nan)
vals = ['Miami','San Francisco']
a = data[data['Location'].isna()].index
b = np.random.choice(vals,size=len(a))
data.loc[a,'Location'] = b
data['Location'] = data['Location'].astype('category')

# 08.
# print(data['Previous_Fraudulent_Transactions'].isnull().sum())
data['Previous_Fraudulent_Transactions'] = data['Previous_Fraudulent_Transactions'].replace(['N/A','NULL','ERROR','UNKNOWN'],np.nan)
data['Previous_Fraudulent_Transactions'] = data['Previous_Fraudulent_Transactions'].astype('Int8')

# 09.
data['Account_Age'] = pd.to_numeric(data['Account_Age'],errors='coerce')
data['Account_Age'] = data['Account_Age'].astype('Int8')
Q1 = data['Account_Age'].quantile(0.25)
Q3 = data['Account_Age'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data['Account_Age'] = data['Account_Age'].clip(lower,upper)


# 10.
data['Number_of_Transactions_Last_24H'] = pd.to_numeric(data['Number_of_Transactions_Last_24H'],errors='coerce')
data['Number_of_Transactions_Last_24H'] = data['Number_of_Transactions_Last_24H'].astype('Int8')
Q1 = data['Number_of_Transactions_Last_24H'].quantile(0.25)
Q3 = data['Number_of_Transactions_Last_24H'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data['Number_of_Transactions_Last_24H'] = data['Number_of_Transactions_Last_24H'].clip(lower,upper)


# 11.
# print(data['Payment_Method'].info())
data['Payment_Method'] = data['Payment_Method'].replace(['NULL','ERROR','N/A','UNKNOWN','Invalid Method'],np.nan)
valss = ['UPI','Debit Card','Net Banking','Credit Card']
aa = data[data['Payment_Method'].isna()].index
bb = np.random.choice(valss,size=len(aa))
data.loc[aa,'Payment_Method'] = bb
data['Payment_Method'] = data['Payment_Method'].astype('category')

# 12.
data['Fraudulent'] = pd.to_numeric(data['Fraudulent'],errors='coerce')
data['Fraudulent'] = data['Fraudulent'].astype('Int16')


print(data.info())

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder,LabelEncoder,RobustScaler,StandardScaler
 
X = data.drop('Fraudulent',axis=1)
y = data['Fraudulent']
X_train,X_test,y_train,y_test = train_test_split(
    X,y,train_size=0.8,random_state=42,shuffle=False
)

