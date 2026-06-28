#Scikit-Learn

#🔁 Simple Analogy:
#Data Science = Full hospital system (doctors, labs, medicine's, Medical Departments, administration)
#Machine Learning = Just the surgical unit — advanced, powerful, but focused.

# Data splitting (training,testing,cross validation)
# Data Preprocessing (encode,scaling,impute,split)
# Model Selection / Building
# Model Training
# Model Prediction
# Model Evaluation
# Model Improvements
# PipeLine
# Dimensionally Reduction
# Model Export and deployment


'''
1.Data Splitting:.
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

data = pd.read_csv(r"D:\MLL.csv",encoding='latin1',low_memory=False)

X = data.drop('City')
y = data['City']

X_train,X_test,y_train,y_test = train_test_split(
    X,y,train_size=0.8,random_state=42.shuffle=False
)
print(X_train.shape,y_train.shape)
print(y_test.shape,y_train.shape)

from sklearn.model_selection import train_test_split
import pandas as pd

data = pd.read_csv(r"D:\MLL.csv",encoding='latin1')
X = data['City']
y = data['City']
X_train,X_test,y_train,y_test = train_test_split(
    X,y,train_size=0.8,random_state=42,shuffle=False
)
print(f"Train: {X_train.shape,y_train.shape}")
print(f"Test: {X_test.shape,y_test.shape}")



#Data PreProcessing:

#LabelEncoding ==> 2 categories (male/female)
#OnehotEncoding ==> more than 2 (Grw/Fsd/Lhr,Jrw..)

import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder, OneHotEncoder

data = pd.read_csv(r"D:\MLL.csv",encoding='latin1')
data['Gender'] = data['Gender'].astype('category')
data['Purchased'] = data['Purchased'].astype('category')
data['City'] = data['City'].astype('object')


cat = data.select_dtypes(include=['category']).columns
le = LabelEncoder()
for col in cat:
    data[col] = le.fit_transform(data[col])
print(data)

obj = data.select_dtypes(include=['object']).columns
ohe = OneHotEncoder(sparse_output=False,handle_unknown='ignore')
encoded = ohe.fit_transform(data[obj])
a = pd.DataFrame(encoded,columns=ohe.get_feature_names_out(obj))
data = data.drop(obj,axis=1)
con= pd.concat([a,data],axis=1)
print(con)



import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder,OneHotEncoder
from sklearn.preprocessing import MinMaxScaler,StandardScaler,RobustScaler,MaxAbsScaler

data = pd.read_csv(r"D:\MLL.csv",encoding='latin1',memory_map=False)



data['Gender'] = data['Gender'].astype('category')
data['Purchased'] = data['Purchased'].astype('category')
data['City'] = data['City'].astype('object')


obj = data.select_dtypes(include=['category']).columns
le = LabelEncoder()
for col in obj:
    data[col] = le.fit_transform(data[col])

objs = data.select_dtypes(include=['object']).columns
ohe = OneHotEncoder(handle_unknown='ignore',sparse_output=False)
encoded = ohe.fit_transform(data[objs])
a = pd.DataFrame(encoded,columns=ohe.get_feature_names_out(objs))
data = data.drop(objs,axis=1).reset_index(drop=True)
data = pd.concat([data,a],axis=1)

import pandas as pd
from sklearn.preprocessing import LabelEncoder,OneHotEncoder,RobustScaler

data = pd.read_csv(r"D:\MLL.csv",encoding='latin1')

scal = RobustScaler()
cols = data[['Age']]
a = scal.fit_transform(cols)
print(a)

X = data.drop('Salary',axis=1)   # sab features (without one-hot target)
y = data['Salary']                             # encoded target (City)
X_train, X_test, y_train, y_test = train_test_split(X, y, train_size=0.8, random_state=42, shuffle=False)
print(data)


#Model Selection:

#Regression: input num/obj/category but output must be predicted as numeric.
#Classification: input num/obj/category but must be predicted as obj.
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder,OneHotEncoder
from sklearn.preprocessing import MinMaxScaler,StandardScaler,RobustScaler,MaxAbsScaler
from sklearn.linear_model import LinearRegression

data = pd.read_csv(r"D:\MMLL.csv",encoding='latin1',low_memory=False)

# X_train = input given data and y_train = output from given input                         #VIPPP
# X_test = new input data and y_test = output  from new given input

model = LinearRegression()
X = data[['Age']]
y = data['Salary']
model.fit(X,y)
pred = model.predict([[60]])
print(pred)
'''

'''

#Multiple Linear Regression
#simple,multiple,ridge,lasso,ElasticNet

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder,OneHotEncoder
from sklearn.linear_model import LinearRegression

data = pd.read_csv(r"D:\MLL.csv",encoding='latin1',low_memory=False)

data[['CustomerID','Age','Salary']] = data[['CustomerID','Age','Salary']].astype(int)
data[['Gender','Purchased']] = data[['Gender','Purchased']].astype('category')
data['City'] = data['City'].astype('object')

cat = data.select_dtypes(include=['category']).columns
le = LabelEncoder()
for col in cat:
    data[col] = le.fit_transform(data[col])

obj = data.select_dtypes(include=['object']).columns
ohe = OneHotEncoder(sparse_output=False,handle_unknown='ignore')
encoded = ohe.fit_transform(data[obj])
a = pd.DataFrame(encoded,columns=ohe.get_feature_names_out(obj))
b = data.drop(obj,axis=1)
df = pd.concat([a,b],axis=1)

X = df.drop('Salary',axis=1)
y = df['Salary']
X_train,X_test,y_train,y_test = train_test_split(
    X,y,train_size=0.8,random_state=42,shuffle=False
)
print(df)
df.to_csv(r"D:\MMLL.csv",index=False)

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler

data = pd.read_csv(r"D:\MMLL.csv",encoding='latin',low_memory=False)

model = LinearRegression()
X = data[['Age']]
y = data['Salary']
model.fit(X,y)
pred = model.predict([[222]])
print(pred)



import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, OneHotEncoder
from sklearn.linear_model import LinearRegression

data = pd.read_csv(r"D:\M.csv",encoding='latin1',low_memory=False)


data[['CustomerID','Age','Salary']] = data[['CustomerID','Age','Salary']].astype(int)
data[['Gender','Purchased']] = data[['Gender','Purchased']].astype('category')
# data['City'] = data['City'].astype('object')

cat = data.select_dtypes(include=['category']).columns
le = LabelEncoder()
for col in cat:
    data[col] = le.fit_transform(data[col])

obj = data.select_dtypes(include=['object']).columns
ohe = OneHotEncoder(sparse_output=False,handle_unknown='ignore')
encoded = ohe.fit_transform(data[obj])
a = pd.DataFrame(encoded,columns=ohe.get_feature_names_out(obj))
b = data.drop(obj,axis=1)
df = pd.concat([a,b],axis=1)


X = df[['CustomerID','Age','Purchased']]
y = df['Salary']
X_train,X_test,y_train,y_test = train_test_split(
    X,y,train_size=0.8,random_state=2,shuffle=False
)
print(df)                   #52993



import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.linear_model import Ridge,Lasso,ElasticNet

data = pd.read_csv(r"D:\MMLL.csv",encoding='latin1',low_memory=False)

X = data[['CustomerID','Age','Purchased']]
y = data['Salary']

X_train,X_test,y_train,y_test = train_test_split(
    X,y,train_size=0.8,random_state=42,shuffle=False
)

model_0 = LinearRegression()
model_0.fit(X,y)
pred = model_0.predict([[7,23,1]])

model = Ridge(alpha=1.0)
model.fit(X_train,y_train)
pred = model.predict([[12,22,0]])

model1 = Lasso(alpha=1.0)
model1.fit(X,y)
pre = model1.predict([[2,22,1]])

model2 = ElasticNet(alpha=0.5,l1_ratio=0.5)
model2.fit(X,y)
pred = model2.predict([[5,20,0]])

print(pred)

model = LinearRegression()
model.fit(X,y)
pred = model.predict([[10,30,1]])

model1 = Ridge(alpha=1.0)
model1.fit(X,y)
pred = model1.predict([[10,30,1]])

model2 = Lasso(alpha=1.0)
model2.fit(X,y)
pred = model2.predict([[10,30,1]])

#Non-Linear Regression:

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
import pandas as pd

data = pd.read_csv(r"D:\MMLL.csv",encoding='latin1',low_memory=False)

X = data[['CustomerID','Gender','Purchased']]
y = data['Salary']
X_train,X_test,y_train,y_test = train_test_split(
    X,y,train_size=0.8,random_state=42,shuffle=False
)

model = PolynomialFeatures(degree=3)
xtr = model.fit_transform(X_train)
xts = model.transform(X_test)

model1 = LinearRegression()
a = model1.fit(xtr,y_train)
pred = model1.predict(xts)
print(pred) 

import pandas as pd
from sklearn.tree import DecisionTreeRegressor
from sklearn.model_selection import train_test_split

data = pd.read_csv(r"D:\MMLL.csv",encoding='latin1',low_memory=False)

X = data[['CustomerID','Gender','Purchased']]
y = data['Salary']
X_train,X_test,y_train,y_test = train_test_split(
    X,y,train_size=0.8,random_state=42,shuffle=False
)
model = DecisionTreeRegressor(max_depth=None,random_state=42)
model.fit(X_train,y_train)
pred = model.predict(X_test)
print(pred)

model7 = RandomForestRegressor(n_estimators=100,random_state=42)
model7.fit(X_train,y_train)
pred = model7.predict(X_test)
print(pred)

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.tree import DecisionTreeRegressor

data = pd.read_csv(r"D:\MMLL.csv",encoding='latin1',low_memory=False)

X = data[['Age','Purchased']]
y = data['Salary']
X_train,X_test,y_train,y_test = train_test_split(
    X,y,train_size=0.8,random_state=42
)

from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
import pandas as pd

data = pd.read_csv(r"D:\MMLL.csv",encoding='latin',low_memory=False)

X = data[['Age','Purchased']]
y = data['City_Grw']
X_train,X_test,y_train,y_test = train_test_split(
    X,y,train_size=0.8,random_state=42,shuffle=False
)

model = LogisticRegression(max_iter=1000)
model.fit(X_train,y_train)
pred = model.predict(X_test)
print(pred)


#Regression:

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import PolynomialFeatures
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression,Lasso,Ridge,ElasticNet
from sklearn.linear_model import LogisticRegression
data = pd.read_csv(r"D:\MMLL.csv",encoding='latin1',low_memory=False)

X = data[['Age','Purchased','Gender']]
y = data['City_Grw']
X_train,X_test,y_train,y_test = train_test_split(
    X,y,random_state=42,shuffle=False
)

# model = LinearRegression()
# model.fit(X,y)
# pred = model.predict([[2,1]])
# print(pred)

# model1 = Ridge(alpha=1.0)
# model1.fit(X,y)
# pred = model1.predict([[20,0,1]])
# print(pred)

# model2 = Lasso(alpha=1.0)
# model2.fit(X,y)
# pred = model2.predict([[2,1,0]])
# print(pred)

# model3 = ElasticNet(alpha=0.5,l1_ratio=0.5)
# model3.fit(X,y)
# pred = model3.predict([[90,0,0]])
# print(pred)

# model4 = PolynomialFeatures(degree=3)
# xtr = model4.fit_transform(X_train)
# xts = model4.transform(X_test)
# model5 = LinearRegression()
# model5.fit(xtr,y_train)
# pred = model5.predict(xts)
# print(pred)

# model6 = DecisionTreeRegressor(max_depth=None,random_state=42)
# model6.fit(X_train,y_train)
# pred = model6.predict(X_test)
# print(pred)

# model7 = RandomForestRegressor(n_estimators=100,random_state=42)
# model7.fit(X_train,y_train)
# pred = model7.predict(X_test)
# print(pred)



#Classification:

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC

data = pd.read_csv(r"D:\MMLL.csv",encoding='latin1',low_memory=False)

X = data[['Age','Salary','Purchased']]
y = data['City_Grw']
X_train,X_test,y_train,y_test = train_test_split(
    X,y,random_state=42,shuffle=False
)

# model = LogisticRegression(max_iter=1000)
# model.fit(X_train,y_train)
# pred = model.predict(X_test)
# print(pred)

# model1 = DecisionTreeClassifier(random_state=42)
# model1.fit(X_train,y_train)
# pred = model1.predict(X_test)
# print(pred)

# model2 = RandomForestClassifier(n_estimators=100)
# model2.fit(X_train,y_train)
# pred = model2.predict(X_test)
# print(pred)

# model3 = KNeighborsClassifier(n_neighbors=5)
# model3.fit(X_train,y_train)
# pred = model3.predict(X_test)
# print(pred)

# model4 = SVC(kernel='linear')
# model4.fit(X_train,y_train)
# pred = model4.predict(X_test)
# print(pred)


import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder,OneHotEncoder,PolynomialFeatures
from sklearn.preprocessing import RobustScaler
from sklearn.linear_model import LinearRegression,Lasso,Ridge,ElasticNet
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier

data = pd.read_csv(r"D:\MLL.csv",encoding='latin1')

data[['Gender','Purchased']] = data[['Gender','Purchased']].astype('category')
data['City'] = data['City'].astype('object')
data[['CustomerID','Salary','Age']] = data[['CustomerID','Salary','Age']].astype('int')

le = LabelEncoder()
cols = data.select_dtypes(include=['category']).columns
for col in cols:
    data[col] = le.fit_transform(data[col])

ohe = OneHotEncoder(sparse_output=False,handle_unknown='ignore')
colss = data.select_dtypes(include=['object']).columns
encoded = ohe.fit_transform(data[colss])
a = pd.DataFrame(encoded,columns=ohe.get_feature_names_out(colss))
data = data.drop(colss,axis=1)
b = pd.concat([data,a],axis=1)

X = b[['Age','CustomerID','Purchased']]
y = b['Salary']
X_train,X_test,y_train,y_test = train_test_split(
    X,y,train_size=0.8,random_state=42,shuffle=False
)


scal = RobustScaler()
colsss = b.select_dtypes(include=['int']).columns
df = scal.fit_transform(b[colsss])

#Regression

X = b[['Age','CustomerID','Purchased']]
y = b['City_X']
X_train,X_test,y_train,y_test = train_test_split(
    X,y,train_size=0.8,random_state=42,shuffle=False
)

model = LinearRegression()
model.fit(X,y)
pred = model.predict([[0,0,0]])

model2 = Lasso(alpha=1.0)
model.fit(X,y)
pred = model.predict([[0,0,0]])

model3 = Ridge(alpha=1.0)
model3.fit(X,y)
pred = model3.predict([[0,0,0]])

model4 = ElasticNet(l1_ratio=0.5,alpha=0.5)
model4.fit(X,y)
pred = model4.predict([[0,0,0]])

model5 = PolynomialFeatures(degree=3)
xtr = model5.fit_transform(X_train)
xts = model5.transform(X_test)
model6 = LinearRegression()
model6.fit(xtr,y_train)
pred = model6.predict(xts)

model7 = DecisionTreeRegressor(max_depth=None,random_state=42)
model7.fit(X,y)
pred = model7.predict([[0,0,0]])

model8 = RandomForestRegressor(n_estimators=100)
model8.fit(X,y)
pred = model8.predict([[0,0,0]])

#Classification:

model9 = LogisticRegression(random_state=42)
model9.fit(X,y)
pred = model9.predict([[0,0,0]])

model10 = DecisionTreeClassifier(max_depth=None,random_state=42)
model10.fit(X,y)
pred = model10.predict([[0,0,0]])

model11 = RandomForestClassifier(n_estimators=100)
model11.fit(X,y)
pred = model11.predict([[0,0,0]])
print(pred)


# Model Evaluation: 
                 #analyze model accuracy and its weaknesses in real unseen data that model 'test', after trained and test to model.
#model overfit: (ratta system)
#model underfit: (both training and testing low)
#model good: (model learn dataset patterns accurate)

# Regression: (R2,MAE,RMSE,MAPE,Explained Variance)

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import PolynomialFeatures
from sklearn.tree import DecisionTreeRegressor,DecisionTreeClassifier
from sklearn.ensemble import RandomForestRegressor,RandomForestClassifier
from sklearn.linear_model import LinearRegression,Lasso,Ridge,ElasticNet
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import r2_score,mean_absolute_error,mean_squared_error,accuracy_score,recall_score,precision_score,f1_score,confusion_matrix
data = pd.read_csv(r"D:\0.csv",encoding='latin1',low_memory=False)

X = data[['Age','Income','Married','Experience']]
y = data['Buy_House']
X_train,X_test,y_train,y_test = train_test_split(
    X,y,random_state=42,shuffle=False
)

# Regression

# Score:

# model = LinearRegression()
# model.fit(X_train,y_train)
# pred = model.predict(X_test)
# eval = model.score(X_train,y_train)
# evall = model.score(X_test,y_test)
# print(eval,'\n',evall)


# model1 = Ridge(alpha=1.0)
# model1.fit(X,y)
# pred = model1.predict(X_test)
# eval = model1.score(X_train,y_train)
# evall = model1.score(X_test,y_test)
# print(eval,'\n',evall)


# model2 = Lasso(alpha=1.0)
# model2.fit(X,y)
# pred = model2.predict([[2,1,0]])
# eval = model2.score(X_train,y_train)
# evall = model2.score(X_test,y_test)
# print(eval,'\n',evall)

# model3 = ElasticNet(alpha=0.5,l1_ratio=0.5)
# model3.fit(X,y)
# pred = model3.predict([[90,0,0]])
# eval = model3.score(X_train,y_train)
# evall = model3.score(X_test,y_test)
# print(eval,'\n',evall)

# model4 = PolynomialFeatures(degree=3)
# xtr = model4.fit_transform(X_train)
# xts = model4.transform(X_test) 
# model5 = LinearRegression()
# model5.fit(xtr,y_train)
# pred = model5.predict(xts)
# eval = model5.score(X_train,y_train)
# evall = model5.score(X_test,y_test)
# print(eval,'\n',evall)


# model6 = DecisionTreeRegressor(max_depth=None,random_state=42)
# model6.fit(X_train,y_train)
# pred = model6.predict(X_test)
# eval = model6.score(X_train,y_train)
# evall = model6.score(X_test,y_test)
# print(eval,'\n',evall)


# model7 = RandomForestRegressor(n_estimators=100,random_state=42)
# model7.fit(X_train,y_train)
# pred = model7.predict(X_test)
# eval = model7.score(X_train,y_train)
# evall = model7.score(X_test,y_test)
# print(eval,'\n',evall)





# model = LogisticRegression(max_iter=1000)
# model.fit(X_train,y_train)
# pred = model.predict(X_test)
# eval = model.score(X_train,y_train)
# evall = model.score(X_test,y_test)
# print(eval,'\n',evall)


# model1 = DecisionTreeClassifier(random_state=42)
# model1.fit(X_train,y_train)
# pred = model1.predict(X_test)
# eval = model1.score(X_train,y_train)
# evall = model1.score(X_test,y_test)
# print(eval,'\n',evall)


# model2 = RandomForestClassifier(n_estimators=100)
# model2.fit(X_train,y_train)
# pred = model2.predict(X_test)
# eval = model2.score(X_train,y_train)
# evall = model2.score(X_test,y_test)
# print(eval)
# print(evall) 


# model3 = KNeighborsClassifier(n_neighbors=5)
# model3.fit(X_train,y_train)
# pred = model3.predict(X_test)
# print(pred)
# eval = model3.score(X_train,y_train)
# evall = model3.score(X_test,y_test)
# print(eval,'\n',evall)

# model4 = SVC(kernel='linear')
# model4.fit(X_train,y_train)
# pred = model4.predict(X_test)
# print(pred)'
# eval = model4.score(X_train,y_train)
# evall = model4.score(X_test,y_test)
# print(eval,'\n',evall)


# MAE (Mean Absolute Error)
# model give avg % of small and big mistakes equally weithage.

#Train --> train/entries * 100  (%)
#Test --> test/entries * 100  (%)
# train% - test% = less than 5.

# model = LogisticRegression()
# model.fit(X_train,y_train)
# pred = model.predict(X_train)
# predd = model.predict(X_test)

# eval = mean_absolute_error(y_train,pred)
# evall = mean_absolute_error(y_test,predd)

# # Calculate normal MAE%:
# t = y.max()-y.min()
# a = eval/t*100
# b = evall/t*100
# print(a-b)                  # -0.8 (magnitude)-+ ==> +0.8 is less than 5 that's a healthy goodfit.


# model = DecisionTreeRegressor(max_depth=None)
# model.fit(X_train,y_train)
# pred = model.predict(X_test)

# eval = model.score(X_train,y_train)
# evall = model.score(X_test,y_test)
# print(eval,'\n',evall)


# model1 = DecisionTreeRegressor(max_depth=None)
# model1.fit(X_train,y_train)
# pred = model1.predict(X_train)
# predd = model1.predict(X_test)

# eva = mean_absolute_error(pred,y_train)
# evva = mean_absolute_error(predd,y_test)

# t = y.max()-y.min()
# a = eva/t*100
# b = evva/t*100
# print(a-b)



# RMSE
# In real life big mistakes will dangerous , rmse use for check big mistakes punishment and,
# contain weithage seperatelly as compare MAE equally weight.

# model = LinearRegression()
# model.fit(X_train,y_train)
# pred = model.predict(X_train)
# predd = model.predict(X_test)

# eva = mean_squared_error(y_train,pred)
# evva = mean_squared_error(y_test,predd)
# print(eva)
# # print(evva)

# t = y.max()-y.min()
# a = eva/t*100
# b = evva/t*100
# print(a-b)


# Classification:
#Accuracy: 
# Total predictions me se kitni sahi thi
model = LogisticRegression()
model.fit(X_train,y_train)
pred = model.predict(X_train)
predd = model.predict(X_test)

eval = accuracy_score(y_train,pred)
evall = accuracy_score(y_test,predd)
print(eval,evall)


# Precision:
# Jab model positive bole, kitni dafa sahi tha
model1 = LogisticRegression()
model1.fit(X_train,y_train)
pred = model1.predict(X_train)
predd = model1.predict(X_test)

eval = precision_score(y_train,pred)
evall = precision_score(y_test,predd)

t = y.max()-y.min()
a = eval/t*100
b = evall/t*100
print(a-b)



# Recall:
# Actual positive me se kitni predict hui (miss kam
model2 = LogisticRegression()
model2.fit(X_train,y_train)
pred = model2.predict(X_train)
predd = model2.predict(X_test)

eval = recall_score(y_train,pred)
evall = recall_score(y_test,predd)

t = y.max()-y.min()
a = eval/t*100
b = evall/t*100
print(a-b)



# F1:
# Precision aur Recall ka balance (overall positive prediction quality)
model3 = LogisticRegression()
model3.fit(X_train,y_train)
pred = model3.predict(X_train)
predd = model3.predict(X_test)

eval = f1_score(y_train,pred)
evall = f1_score(y_test,predd)
# print(a-b)

t = y.max()-y.min()
a = eval/t*100
b = evall/t*100
print(a-b)


# Confusion Matrix:
# Confusion Matrix batata hai model ne har class me kitni sahi aur galat predictions ki, 
# yani True Positive, True Negative, False Positive, False Negative ka breakdown.
model4 = DecisionTreeClassifier()
model4.fit(X_train,y_train)
pred = model4.predict(X_train)
predd = model4.predict(X_test)

eval = confusion_matrix(y_train,pred)
evall = confusion_matrix(y_test,predd)
# print(a-b)

t = y.max()-y.min()
a = eval/t*100
b = evall/t*100
print(a-b)


# Adv Sklearn:


import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder,LabelEncoder,StandardScaler,RobustScaler,PolynomialFeatures
from sklearn.metrics import r2_score,recall_score
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression,LogisticRegression





# Model Improvement:
                   # after analysis model weaknesses in evaluation, for fill weaknesses to use model improvement. 

# Model Choice anf algorithms (xg,light)
# Hyperparameter Tuning (max_depth,alpha...)
# Data Handling(deep pre-processing)
# Feature Engineering 




# Model Import:

# data = pd.read_csv(r"link.csv")
# df = [1,2,3,4,5]
# df.to_csv(r"link.csv",index=False)


#ColumnTransformer & Feature Pipelines

data = pd.read_csv(r"D:\0.csv",low_memory=False,encoding='latin1')

X = data.drop('Salary')
y = data['Salary']

X_train,X_test,y_train,y_test = train_test_split(
    X,y,train_size=0.8,shuffle=False
)

obj_cols = ['City']
num_cols = ['Customer_ID','Age']
cat_cols = ['Gender','Purchased']

num_pipeline = Pipeline([
    ('impute',SimpleImputer(strategy='median')),
    ('scaler',RobustScaler())
])
obj_pipeline = Pipeline([
    ('encoder',OneHotEncoder(handle_unknown='ignore')),
    ('impute',SimpleImputer(strategy='most_frequent'))
])

preprocessor = ColumnTransformer([
    ('num',num_pipeline,num_cols),
    ('obj',obj_pipeline,obj_cols),
    ('binary','passthrough',cat_cols)
])

train = preprocessor.fit_transform(X_train)
test = preprocessor.transform(X_test)

print(train)
print(test)



# End-to-End Machine Learning Pipelines

data = pd.read_csv(r"D:\0.csv",low_memory=False,encoding='latin1')

X = data.drop('Salary')
y = data['Salary']
X_train,X_test,y_train,y_test = train_test_split(
    X,y,train_size=0.8,shuffle=False
)
num_col = ['Customer_ID','Age']
obj_col = ['City']
cat_col = ['Gender','Purchased']

num_pipeline = Pipeline([
    ('imputer',SimpleImputer(strategy='median')),
    ('scaler',RobustScaler())
])
obj_pipeline = Pipeline([
    ('impute',SimpleImputer(strategy='most_frequent')),
    ('encoder'),OneHotEncoder(handle_unknown='ignore')
])
preprocessor = ColumnTransformer(
    ('num',num_pipeline,num_col),
    ('obj',obj_pipeline,obj_col),
    ('binary','passthrough',cat_col)
)
# train = preprocessor.fit_transform(X_train)
# test = preprocessor.transform(X_test)
# print(train)
# print(test)

reg = Pipeline([
    ('preprocessor',preprocessor),
    ('reg',LinearRegression())
])
reg.fit(X_train,y_train)

trainn = reg.predict(X_train)
testt = reg.predict(X_test)

eval = reg.score(trainn,y_train)
evall = reg.score(testt,y_test)

print(eval,evall)


# Boosting Models Integration

# Boosting Models (XGBoost, LightGBM, CatBoost)
# Completed libs. xg and gbm

# Boosters inside Full Pipelines




Optimization(internal features -n_estimate, -max_depth) 
      Hyperparameter(internal features and specific) Tuning on Full Pipeline:

    - max_depth → tree ka depth
    - learning_rate → step size for each tree
    - n_estimators → number of trees
    - subsample → fraction of data per tree
    - colsample_bytree → fraction of features per tree

Ensembles(use multiple models and their outputs to combine for better performance)
    Voting:
            Base models = 3 doctors ka opinion
    Stacking:
                  Meta model = senior doctor jo base doctors ke opinions ko analyze karke final decision de
    Base models = 3 doctors ka opinion

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, KFold, cross_val_predict
from sklearn.preprocessing import RobustScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.metrics import mean_squared_error, r2_score

# Ensemble / stacking
from sklearn.linear_model import Ridge
from sklearn.ensemble import VotingRegressor

# Boosting models (full libraries)
import xgboost as xgb
import lightgbm as lgb
from catboost import CatBoostRegressor

data = pd.read_csv(r"D:\0.csv", low_memory=False, encoding='latin1')

X = data.drop('Salary', axis=1)
y = data['Salary']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, train_size=0.8, shuffle=False
)


num_cols = ['Customer_ID', 'Age']       # numeric
obj_cols = ['City']                     # categorical with many unique values
cat_cols = ['Gender','Purchased']       # binary / small categorical

num_pipeline = Pipeline([
    ('imputer', SimpleImputer(strategy='median')),
    ('scaler', RobustScaler())
])

obj_pipeline = Pipeline([
    ('imputer', SimpleImputer(strategy='most_frequent')),
    ('encoder', OneHotEncoder(handle_unknown='ignore'))
])

preprocessor = ColumnTransformer([
    ('num', num_pipeline, num_cols),
    ('obj', obj_pipeline, obj_cols),
    ('binary', 'passthrough', cat_cols)
])



VIP

xgb_model = xgb.XGBRegressor(
    objective='reg:squarederror', n_estimators=100, learning_rate=0.1, max_depth=4, random_state=42
)

lgb_model = lgb.LGBMRegressor(
    n_estimators=100, learning_rate=0.1, max_depth=4, random_state=42
)

cat_model = CatBoostRegressor(
    iterations=100, learning_rate=0.1, depth=4, verbose=0, random_state=42
)

voting_model = VotingRegressor([
    ('xgb', xgb_model),
    ('lgb', lgb_model),
    ('cat', cat_model)
])

voting_pipeline = Pipeline([
    ('preprocessor', preprocessor),
    ('voting', voting_model)
])

# Fit voting ensemble
voting_pipeline.fit(X_train, y_train)
y_pred_train = voting_pipeline.predict(X_train)
y_pred_test = voting_pipeline.predict(X_test)

print("=== Voting Ensemble Performance ===")
print("Train RMSE:", np.sqrt(mean_squared_error(y_train, y_pred_train)))
print("Test RMSE:", np.sqrt(mean_squared_error(y_test, y_pred_test)))
print("Train R2:", r2_score(y_train, y_pred_train))
print("Test R2:", r2_score(y_test, y_pred_test))



cv = KFold(n_splits=5, shuffle=True, random_state=42)
# Base model predictions on train for stacking
pred_train_xgb = cross_val_predict(xgb_model, preprocessor.fit_transform(X_train), y_train, cv=cv)
pred_train_lgb = cross_val_predict(lgb_model, preprocessor.transform(X_train), y_train, cv=cv)
pred_train_cat = cross_val_predict(cat_model, preprocessor.transform(X_train), y_train, cv=cv)

stack_train = np.column_stack([pred_train_xgb, pred_train_lgb, pred_train_cat])

# Train base models on full training set for test predictions
xgb_model.fit(preprocessor.transform(X_train), y_train)
lgb_model.fit(preprocessor.transform(X_train), y_train)
cat_model.fit(preprocessor.transform(X_train), y_train)

pred_test_xgb = xgb_model.predict(preprocessor.transform(X_test))
pred_test_lgb = lgb_model.predict(preprocessor.transform(X_test))
pred_test_cat = cat_model.predict(preprocessor.transform(X_test))

stack_test = np.column_stack([pred_test_xgb, pred_test_lgb, pred_test_cat])

# Meta model
meta_model = Ridge()
meta_model.fit(stack_train, y_train)
y_pred_stack = meta_model.predict(stack_test)

print("\n=== Stacking Ensemble Performance ===")
print("Test RMSE:", np.sqrt(mean_squared_error(y_test, y_pred_stack)))
print("Test R2:", r2_score(y_test, y_pred_stack))


Advanced Feature Selection:.
                            (use relevent columns to reduce redundancy)



Real-World Modeling

Imbalanced Data Handling
    data not distributed equally (fraud 80%, legal 20%)

Model Interpretation & Explainability
    (most complex models give output, but we don't know.. to understand this models's decision use interpretation)

01. Global(overall model behaviour)
    i-Features Importance(tree based model auto model decision logic check)
    fi_df = pd.DataFrame({'Feature': X_train.columns, 'Importance': clf.feature_importances_})
fi_df.sort_values('Importance', ascending=False, inplace=True)
fi_df.plot.barh(x='Feature', y='Importance')

    ii-Permutations(shuufle)
    from sklearn.inspection import permutation_importance
perm = permutation_importance(clf, X_test, y_test, n_repeats=10, random_state=42)

    iii-Shap
    import shap
explainer = shap.TreeExplainer(clf)
shap_values = explainer.shap_values(X_test)
shap.summary_plot(shap_values[1], X_test)  # [1] for positive class

    iv-Partial dependence plot(change feature value & change prediction effect)
    from sklearn.inspection import plot_partial_dependence
plot_partial_dependence(clf, X_train, features=['feature1','feature2'])

02. Local(explain single prediction)
    i-Shap(explain single prediction)
    shap.force_plot(explainer.expected_value[1], shap_values[1][0,:], X_test.iloc[0,:])

    ii-LIME(apply local model & explain single prediction)
    import lime
import lime.lime_tabular

explainer_lime = lime.lime_tabular.LimeTabularExplainer(
    X_train.values, feature_names=X_train.columns, class_names=['0','1'], mode='classification'
)
exp = explainer_lime.explain_instance(X_test.iloc[0].values, clf.predict_proba, num_features=5)
exp.show_in_notebook(show_table=True)'''





# Production Mastery
# Model Persistence & Versioning
# Production-Ready ML Systems
                            # "After Projects"
   
   # SK-Learn Adv:.

# Advanced Pipelines
# 1. Advanced Data Preprocessing
# 2. ColumnTransformer & Feature Pipelines
# 3. End-to-End Machine Learning Pipelines

# Boosting Models Integration
# 4. Boosting Models (XGBoost, LightGBM, CatBoost)
# 5. Boosters inside Full Pipelines

# Optimization & Ensembles
# 6. Hyperparameter Tuning on Full Pipeline
# 7. Ensemble Learning (Voting & Stacking)
# 8. Advanced Feature Selection

# Real-World Modeling
# 9. Imbalanced Data Handling
# 10. Model Interpretation & Explainability

# Production Mastery
# 11. Model Persistence & Versioning
# 12. Production-Ready ML Systems



