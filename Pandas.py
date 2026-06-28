#Pandas (Panel Data)

#🔁 Simple Analogy:
#Data Science = Full hospital system (doctors, labs, medicine's, Medical Departments, administration)
#Machine Learning = Just the surgical unit — advanced, powerful, but focused.


'''#DATA READING (csv-excel-json)
import pandas as pd
data = pd.read_csv(r"E:\TRIALS.csv")         #csv file exist in E:drive as TRIAL.csv
print(data)

import pandas as pd
data = pd.read_excel(r"E:\Cola.xlsx")        #excel file exist in E:drive as Cola.xlsx
print(data)                                  #for eun excel file 1st install "openpycxl"

import pandas as pd
data = pd.read_json(r"E:\iris.json")         #json file exist in E:drive as iris.json
print(data)

#USING HEAD & TAIL:.
import pandas as pd
data = pd.read_csv(r"E:\TRIALS.csv")
print(data.head())
print(data.tail())

import pandas as pd
data = pd.read_excel(r"E:\Cola.xlsx")
print(data.head())
print(data.tail())

import pandas as pd
data = pd.read_json(r"E:\iris.json")
print(data.head())
print(data.tail())


#Data save in typefile as write:
import pandas as pd
data = {
    "Name":["Subhan","ALii","Malik"],
    "Age" :[17,18,19],
    "Subjects":["phy","che","math"]
}
df = pd.DataFrame(data)
print(df)
df.to_csv("hm.csv",index=False)

import pandas as pd
data = {
    "Name":["Subhan","ALii","Malik"],
    "Age" :[17,18,19],
    "Subjects":["phy","che","math"]
}
df = pd.DataFrame(data)
print(df)
df.to_csv("hmm.xlsx",index=False)

import pandas as pd
data = {
    "Name":["Subhan","ALii","Malik"],
    "Age" :[17,18,19],
    "Subjects":["phy","che","math"]
}
df = pd.DataFrame(data)
print(df)
df.to_csv("hm.json",index=False)


info & describe

import pandas as pd
data = pd.read_csv(r"E:\TRIALS.csv")
print(data.info())

import pandas as pd
data = {
    "name":["Subhan","Malik"],
    "city":["Grw","Fsd"]
}
df = pd.DataFrame(data)
print(df.info())


import pandas as pd
data = {
    "name":["Subhan","Malik","Alii","Ahmed","Asad","Ahsan","Soban","Sir"],
    "age":[17,18,19,20,21,34,20,22],
    "salary":[77000,55500,0,77700,9000,8000,32000,45000],
    "city":["Grw","Fsd","Lhr","Islamabad","Multan","Murree","Sialkot","Daska"]
}
df = pd.DataFrame(data)
print(df)
print("\nDescriptive Statistical:.")
print(df.info())


rows-coloumn(4*2) & coloumn(names)

import pandas as pd
data = {
    "name":["Subhan","Malik","Alii","Ahmed","Asad","Ahsan","Soban","Sir"],
    "age":[17,18,19,20,21,34,20,22],
    "salary":[77000,55500,0,77700,9000,8000,32000,45000],
    "city":["Grw","Fsd","Lhr","Islamabad","Multan","Murree","Sialkot","Daska"]
}
df = pd.DataFrame(data)
print(f"Shape: {df.shape}")
print(f"Coloumns:{df.columns}")

import pandas as pd
data = {
    "name":["Subhan","Malik","Alii","Ahmed","Asad","Ahsan","Soban","Sir"],
    "age":[17,18,19,20,21,34,20,22],
    "salary":[77000,55500,0,77700,9000,8000,32000,45000],
    "city":["Grw","Fsd","Lhr","Islamabad","Multan","Murree","Sialkot","Daska"]
}
df = pd.DataFrame(data)
a =df["age"]
print(a)


select specific columns
filtering rows for manipulation
multiple conditions


----------------------------------------------------------------
----------------------------------------------------------------

import pandas as pd
data = pd.read_csv(r"E:\Trials.csv")
print(data)

import pandas as pd
data = pd.read_excel(r"E:\Cola.xlsx")
print(data)

import pandas as pd
data = pd.read_json(r"E:\iris.json")
print(data)

import pandas as pd
data = {
    "Name":["Subhan","Alii","Malik","Asad","Ahmed","Ahsan","Abdullah","Talha","Haseeb","Soban"],
    "Age":[12,13,15,14,17,16,19,18,22,23],
    "Salary":[150000,90000,870000,34000,23000,65000,55000,21000,20000,15000],
    "Job":["CEO","Employee","Cekertury","Side Area","AEO","CEO","Employee","Cekertury","Side Area","AEO"],
    "City":["Grw","Jrw","Fsd","Lhr","Multan","Islamabad","Murree","Sargodha","Daska","Silakot"],
    "Bonus":[8000,6500,5000,3000,2000,3400,2500,2100,1200,1400]
}
df = pd.DataFrame(data)
print(df)

import pandas as pd
data = {
    "Name":["Subhan","Asad","Ahsan","Ahmed"],
    "Class":["10th","5th","8th","9th"],
    "Subjects":["Physics","Chemistry","Math","English"],
    "Marks":["17/20","15/20","14/20","19/20"]
}
df = pd.DataFrame(data)
print(df)
df.to_csv(r"hm.csv")

import pandas as pd
data = {
    "Name":["Soban","Ahmed","Alii","Malik","Subhan"],
    "Roll no":[24002,23006,2202,2106,3137],
    "Discipine":["BSCS","BSIT","BSAi","BSMath"],
    "Section":["A","C","A","B"]
}
df = pd.DataFrame(data)
print(df)
df.to_excel(r"E:\hmm.xlsx")

import pandas as pd
data = {
    "Name":["Ahmed","Alii","Malik","Asad","Abdullah"],
    "Subjects":["Math","Programming","Calculus","Algebra","Statistics"],
    "Result":["Pass","Pass","Fail","Pass","Fail"],
}
df = pd.DataFrame(data)
print(df)
df.to_json(r"hmmm.json")


import pandas as pd
data = pd.read_csv(r"E:\TRIALS.csv")
print(data.info())
#---
import pandas as pd
data = {
    "Name":["Subhan","Alii","Malik","Asad"],
    "Age":[16,17,18,19]
}
df = pd.DataFrame(data)
print(df)
print(df.info())


import pandas as pd
data = pd.read_excel(r"E:\Cola.csv")
print(data.info())
#---
import pandas as pd
data = {
    "Name":["Subhan","Alii","Malik","Asad"],
    "Age":[16,17,18,19]
}
df = pd.DataFrame(data)
print(df)
print(df.info())


import pandas as pd
data = pd.read_json(r"E:\iris.csv")
print(data.info())
#---
import pandas as pd
data = {
    "Name":["Subhan","Alii","Malik","Asad"],
    "Age":[16,17,18,19]
}
df = pd.DataFrame(data)
print(df)
print(df.info())


import pandas as pd
data = pd.read_csv(r"E:\TRIALS.csv")
print(data.describe())
#---
import pandas as pd
data = {
    "Name":["Asad","Subhan","Anas","Moiz"],
    "City":["12/20","17/20","15/20","16/20"]
}
df = pd.DataFrame(data)
print(df)
print(df.info())


import pandas as pd
data = pd.read_excel(r"E:\Cola.csv")
print(data.describe())
#---
import pandas as pd
data = {
    "Name":["Asad","Husain","Malik","Alii"],
    "City":["Grw","Islamabad","Jrw","Lahor"]
}
df = pd.DataFrame(data)
print(df)
print(df.info())


import pandas as pd
data = pd.read_json(r"E:\iris.csv")
print(data.describe())
#---
import pandas as pd
data = {
    "Name":["Malik","Hassan","Mohsin","Abdullah"],
    "Roll no":[3147,2202,2205,2332]
}
df = pd.DataFrame(data)
print(df)
print(df.info())


import pandas as pd
data = pd.read_csv(r"E:\TRIALS.csv")
print(data.shape)
print(data.columns)

import pandas as pd
data = pd.read_excel(r"E:\Cola.xlsx")
print(data.shape)
print(data.columns)

import pandas as pd
data = pd.read_json(r"E:\iris.json")
print(data.shape)
print(data.columns)


import pandas as pd
data = {
    "name":["Subhan","Alii","Malik","Asad","Anas"],
    "salary":[22000,15000,20000,12000,14000]
}
df =  pd.DataFrame(data)
print(df.shape)
print(df.columns)


import pandas as pd
data = {
    "name":["Subhan","Alii","Malik","Asad","Anas"],
    "age":[16,17,18,19,20],
    "salary":[22000,25000,30000,35000,50000],
    "performance":[5,6,7,8,9]
}
df = pd.DataFrame(data)
print(df["salary"])
print(df[["name","performance"]])                      #access specific columns
age = df[df["salary"]>30000]                           #apply one condition
a = df[(df["age"]>17) & (df["performance"]>6)]         #apply multiple conditions
print(age)
print(a)


# import pandas as pd
# data = {
#     "name":["Subhan","Alii","Malik","Asad","Anas"],
#     "age":[16,17,18,19,20],
#     "salary":[22000,25000,30000,35000,50000],
#     "performance":[5,6,7,8,9]
# }
# df = pd.DataFrame(data)
# print(df["salary"])
# a = df[df["performance"]>6]
# b = df[(df["performance"]>6)&(df["salary"]>25000)]
# print(a)
# print(b)


import pandas as pd
data = {
    "name":["Subhan","Alii","Malik","Anas","Asad"],
    "age":[16,17,18,19,20],
    "subjects":["Phy","Che","Math","Eng","Urdu"],
    "performance":[5.5,6,5.6,6.5,9]
}
df = pd.DataFrame(data)
print(df["subjects"])
print(df[["name","age","subjects","performance"]])
hp = df[(df["performance"]>6)]
print(hp)

# NEW:.
   
# print(df.iloc[1:4])                       #access row's
# print(df.loc[1:3,["age"]])                #access row in specific column
# print(df.sort_values("age"))              #ascending sorting
# print(df.sort_index(ascending=False))     #ascending or descending whole dataset

import pandas as pd
data = {
        'Name': ['Ali','Sara','Ahmed','Zara'],
        'Age': [25,22,30,28]
}
df = pd.DataFrame(data)

# Ascending
a = df.sort_values(by='Age', ascending=True)
print(a)

# Descending
b = df.sort_values(by='Age', ascending=False)
print(b)

import pandas as pd
data = {
        'Name': ['Ali','Sara','Ahmed','Sara'],
        'Age': [25,22,30,28]
}
df = pd.DataFrame(data)
a = df.sort_values(by=['Name','Age'], ascending=[True,False])
print(a)

df_sorted_index = df.sort_index(ascending=False)
print(df_sorted_index)

#Aggregated Data:

import pandas as pd
data = {
    "name":["Subhan",None,"Alii","Malik",None,"Anas"],
    "age":[16,17,None,19,None,None],
    "score":[None,1.6,4.4,None,3.3,None],
    "marks":[20,None,17,15,None,None]
}
df = pd.DataFrame(data)
print(df['age'].max())
print(df['score'].min())
print(df['age'].mean())
print(df['age'].mod())
print(df['marks'].median())


Modifying data:.

insert=>any new data add at any location without changes some
append=>add new data at the end of loaction
update=>updation with old data ,new data
replace=>cut old data and replace 
del/drop=>completely del specific portion

import pandas as pd
data = {
    "name":["Subhan","Alii","Malik","Anas","Asad"],
    "age":[16,17,18,19,20],
    "subjects":["Phy","Che","Math","Eng","Urdu"],
    "score":[1.2,1.4,2.5,4.5,3.4]
}
df = pd.DataFrame(data)

df["Hm"] = [1,2,3,4,5]
print(df)

df.insert(1,"Hm",[1,2,3,4,5])
print(df)

df = df.drop("age",axis=1)
print(df)

df.loc[1,"score"] = 22
print(df)


import pandas as pd
data = {
    "name":["Subhan","Alii","Malik","Anas","Asad"],
    "age":[16,17,18,19,20],
    "subjects":["Phy","Che","Math","Eng","Urdu"],
    "score":[1.2,1.4,2.5,4.5,3.4]
}
df = pd.DataFrame(data)
df.columns = ["a","b","c","d"]                   #all data's columns names change
print(df)

df.rename(columns={"name":"a"},inplace=True)     #specific name change of column
print(df)



import pandas as pd
data = {
    "name":["Subhan","Alii","Malik"],
    "age":[17,18,19],
    "score":[1.3,3,5.5]
}
df = pd.DataFrame(data)
df["Hm"] = [11,22,33]
print(df)

df.insert(1,"Hm",[11,22,33])
print(df)

df.loc[2,"name"] = "Anas"
print(df)

df = df.drop("score",axis=1)
print(df)

====
df.rename(columns={"name":"Name","age":"Age"},inplace=True)
print(df)

df.columns = ["a","s","e"]
print(df)

df['score'] = df["score"]*10
print(df)


Handle Missing Values:

import pandas as pd
data = {
    "name":[None,"Subhan"],
    "age":[None,18],
    "score":[None,3.3]
}
df = pd.DataFrame(data)
print(df.isnull())


import pandas as pd
data = {
    "name":[None,"Subhan"],
    "age":[None,18],
    "score":[None,3.3]
}
df = pd.DataFrame(data)
print(df.isnull().sum())


import pandas as pd
data = {
    "name":[None,"Subhan"],
    "age":[None,18],
    "score":[None,3.3]
}
df = pd.DataFrame(data)
a = df.dropna()
print(a)


import pandas as pd
data = {
    "name":["Subhan","Alii",None],
    "age":[18,19,None],
    "score":[4.4,3.3,None]
}
df = pd.DataFrame(data)
a = df.fillna({
    "name":"Malik",
    "age":15,
    "score":3.3
})
print(a)


import pandas as pd
data = {
    "name":[None,"Subhan","Alii"],
    "age":[17,None,18],
    "score":[None,2.3,None]
}

df = pd.DataFrame(data)
df.loc[0,"name"] = "Malik"
df.loc[1,"age"] = 19
df.loc[0,"score"] = 4.3
df.loc[2,"score"] = 6.4
print(df)


import pandas as pd

data = {
    "name": ["Subhan", None, "Ali", "Anas", "Malik", None],
    "age": [15, 19, None, 16, 17, None],
    "score": [1.2, None, 8.4, 4.4, 3.3, None]
}

df = pd.DataFrame(data)
print(df.ffill())
print("\n")
print(df.bfill())


import pandas as pd
data = {
    "name":["Subhan",None,"Alii"],
    "age":[13,None,18],
    "score":[3.3,None,5.4]
}
df = pd.DataFrame(data)
print(df.isnull().sum())
a = df.dropna()
print(a)
a = df.fillna({
    "name":"Malik",
    "age":17,
    "score":2.2
})
print(a)

import pandas as pd
data = {
    "name":["Subhan",None,"Alii","Malik",None,"Anas"],
    "age":[16,17,None,19,None,None],
    "score":[None,1.6,4.4,None,3.3,None],
    "marks":[20,None,17,15,None,None]
}
df = pd.DataFrame(data)
df.loc[1,"name"] = "Anonymous"
df.loc[4,"name"] = "Candidate"
df.loc[2,"age"] = 18
df.loc[4,"age"] = 34
df.loc[5,"age"] = 23
df.loc[0,"score"] = 8.7
df.loc[3,"score"] = 5.5
df.loc[5,"score"] = 5.9
df.loc[5,"age"] = 8.3
df.loc[1,"marks"] = 18
df.loc[4,"marks"] = 10
df.loc[5,"marks"] = 12
print(df)


import pandas as pd
data = {
    "name":["Subhan",None,"Alii","Malik",None,"Anas"],
    "age":[16,17,None,19,None,None],
    "score":[None,1.6,4.4,None,3.3,None],
    "marks":[20,None,17,15,None,None]
}
df = pd.DataFrame(data)
print(df.ffill())



import pandas as pd
data = {
    "name":["Subhan",None,"Alii","Malik",None,"Anas"],
    "age":[16,17,None,19,None,20],
    "score":[None,1.6,4.4,None,3.3,None],
    "marks":[20,None,17,15,None,None]
}
df = pd.DataFrame(data)
df["name"] = df["name"].fillna("Anonymous")
df["age"] = df["age"].fillna(df["age"].mean())
df["score"] = df["score"].fillna(df["score"].mean())
df["marks"] = df["marks"].fillna(df["marks"].mean())

print(df)


import pandas as pd
data = {
    "name":["Subhan","Alii","Subhan"],
    "age":[12,18,18],
    "score":[1.1,1.1,2.0]
}
df = pd.DataFrame(data)
print(df.drop_duplicates())
print(df.drop_duplicates(subset="name",keep="first"))
print(df.drop_duplicates(subset="name",keep=False))


Group data

import pandas as pd
data = {
    "name":["Subhan","Abdullah","Alii","Subhan","Hassan","Anas"],
    "age":[17,18,19,20,22,24],
    "salary":[20000,25000,30000,35000,35000,10000],
    "marks":[10,50,40,10,35,15],
    "score":[1.2,4.5,6.2,4.5,8.5,4.4]
}
df = pd.DataFrame(data)
print(df)
a = df.groupby(["name","marks"])["marks"].sum()
# a = df.groupby("name")["marks"].max()
print(a)

-------------------

Group data

import pandas as pd
data = {
    "name":["Subhan","Alii","Malik","Anas","Alii","Malik"],
    "marks":[12,14,16,14,16,12],
    "score":[1.2,1.3,4.5,5.6,3.4,2.2],
    "city":["Grw","Jrw","Fsd","Islamabad","Lahore","Gujrat"]
}
df = pd.DataFrame(data)
a = df.groupby("name")["score"].sum()
print(a)
print(' ')
a = df.groupby("city")["marks"].median()
print(a)

import pandas as pd

data = {
    "name":["Subhan","Alii","Malik","Anas","Alii","Malik"],
    "marks":[12,14,16,14,16,12],
    "score":[1.2,1.3,4.5,5.6,3.4,2.2],
    "city":["Grw","Jrw","Fsd","Islamabad","Lahore","Gujrat"]
}
df = pd.DataFrame(data)
a = df.groupby(["name","city"])["score"].sum()
print(a)


Merging/Joining:.


import pandas as pd
d1 = pd.DataFrame({
    "name":["Subhan","Ali","Malik"],             #d1 is right(keyword)
    "marks":[12,13,14],
    "score":[1.1,2.2,3.3]
})
d2 = pd.DataFrame({
    "marks":[12,1,14],                             #d2 is left(keyword)
    "age":[18,19,22],
    "perfromance":[00,00,00]
})
# a = pd.merge(d1,d2,on="marks",how="inner")
a = pd.merge(d1,d2,on="marks",how="right")
print(a)
a = pd.merge(d1,d2,on="marks",how="left")
print(a)


import pandas as pd
d1 = pd.DataFrame({
    "name":["Subhan","Alii","Malik"],
    "age":[13,10,18],
    "score":[1.2,4.5,3.4]
})
d2 = pd.DataFrame({
    "marks":[18,17,20],
    "performance":[11,10,19],
    "age":[80,10,30]
})
a = pd.merge(d1,d2,on="age",how="right")
print(a)

import pandas as pd
d1 = pd.DataFrame({
    "name":["Subhan","Alii","Malik"],
    "marks":[12,11,99],
    "score":[1.2,4.5,7.8],
})
d2 = pd.DataFrame({
    "age":[18,19,99],
    "marks":[90,80,99],
    "performance":[0,0,0]
})
a = pd.merge(d1,d2,on="marks",how="right")
print(a)

Concatenate:.

import pandas as pd
d1 = pd.DataFrame({
    "name":["Subhan","Alii","Malik"],
    "age":[18,19,20]
})
d2 = pd.DataFrame({
    "name":["Asad","Anas","Abdullah"],
    "age":[90,80,70]
})
a = pd.concat([d1,d2],axis=0,ignore_index=False)
print(a)'''


#----------------------------------------------------------------------------------------------------------------------
#----------------------------------------------------------------------------------------------------------------------


'''
#DATA WRANGLING/DATA MANIPULATION/DATA PRE-PROCESSING:::...

# 01: DATA LOADING/COLLECTION:>

#Data collect by dataSets Files (csv,xlsx,json):.
import pandas as pd
data = pd.read_csv(r"E:\TRIALS.csv")
print(data.head(5))

import pandas as pd
data2 = pd.read_excel(r"E:\Cola.xlsx")
print(data2)

import pandas as pd
data3 = pd.read_json(r"E:\iris.json")
print(data3)



Data Collect by API's:.

Data use karna ho (analysis, pandas, loops) → .json() ka Python object hi best hai.
Data ko store, share ya readable print karna ho → json.dumps() use karo.(real json format "double quote")

https://jsonplaceholder.typicode.com/users
https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd
https://pokeapi.co/api/v2/pokemon/ditto
https://jsonplaceholder.typicode.com/posts
https://randomuser.me/api/


import requests

key = "7c32627979e9810c0e22984ee35c0ccb"
url = f"http://api.openweathermap.org/data/2.5/weather?lat=31.456&lon=74.34&appid={key}&units=metric"
a = requests.get(url)
print(a)

import requests

url = "https://jsonplaceholder.typicode.com/users"
a = requests.get(url)                                    #data access normally (in json python' ')
print(a.json())


import requests
import json

url = "https://jsonplaceholder.typicode.com/users"
a = requests.get(url)                            #data convert from python object to "json format for save or read"
b = a.json()
c = json.dumps(b,indent=2)
print(c)


import requests
import pandas as pd

url = "https://jsonplaceholder.typicode.com/users"
a = requests.get(url)
b = a.json()                                 #fix mindset when use f""{[]}"use single quotes in under object for access
for users in b:
     print(f"Name: {users['name']}")
     print(f"Email: {users['email']}")
data = pd.DataFrame(b)
df = data[['name','email']]
print(df)



# 02: DATA READING:.

import pandas as pd
data = pd.read_csv(r"E:\Trials.csv")
print(data.head())
print(data.tail()) 
print(data.info())
print(data.describe())     

print(data.shape)     #70*5
print(data.columns)   #name of columns
print(data.size)      #total rows * columns, e.g 70 * 5 = 350
print(data.values)      #values show in comma seperated values
print(data.dtypes)
print(data.index)     #from 0 to --- enteries

# 03: DATATYPEs:>

astype: int,str,float,obj,boolean
category, to_datetime


# 04: DATA CLEANING & PREPARATION:>

# i) Hndle missing values:

isnull().sum
dropna()
fillna()
interpolate()

import pandas as pd
data = pd.read_csv(r"E:\csv1.csv")
data['Name'] = data['Name'].fillna("Anonymous")
data['ID'] = data['ID'].interpolate().astype(int)
data['Age'] = data['Age'].fillna(data['Age'].mean()).round(0).astype(int)
data['Score'] = data['Score'].interpolate().round(2).astype(float)
print(data)
data.to_excel(r"a.xlsx",index=False)

print(data)
print(data.columns)
print(data.isnull().sum())

data['Score'] = data['Score'].fillna(20)   #specific ak column mein custom values dena
print(data.round(2))

col = ['Score','Age']
data[col] = data[col].fillna(20)           #specific  column(s) mein custom values dena
print(data.round(2))


data['Score'] = data['Score'].fillna(data['Score'].mean())
print(data.round(2))                       #points k baad index kitni values ayein(round)

cols = ['Score','Age']
data[cols] = data[cols].fillna(data[cols].mean())
print(data.round())

data['ID'] = data['ID'].interpolate().astype(int)        #time series sequencial values k liye
print(data)
data['Score'] = data['Score'].interpolate().astype(float)       #powerful for time sequence and also random values
print(data)

cols = ['Score','Age']
data[cols] = data[cols].ffill()
print(data.round(2))
=
cols = ['Score','Age','ID']
data[cols] = data[cols].bfill()
print(data)





# ii) Handle Duplicates:

import pandas as pd
data = pd.read_csv(r"E:\duplicates_practice.csv")
# print(data)
print(data.columns)
a = data.drop_duplicates(subset=['name','email'])
print(a.sort_values(by="customer_id"))

Project:.(Duplicates)

print(data.duplicated())       #False, show whole row not duplictas each other
print(data.duplicated().sum()) #all data must b same 2 rows mean duplicate
a = data['name'].duplicated()   #for specific column same concept(2nd end True)
print(a)
a = data['name'].duplicated().sum()
print(a)
a = data.drop_duplicates(subset=['customer_id'],keep='first')
print(a)
data.groupby(['name','email'])['amount_spent'].sum() #when same person name and his id or info same but amount or something on column different.

Summary of duplicats
data = data.drop_duplicates(subset=['name','email'],keep='first')
data =data.groupby(['name','email'])['amount_spent'].sum()
print(data)

# iii) Outliers:
Outliers tabhi clearly nikalte hain jab sab numbers kreeb kreeb(2,8,4,6,450) ho aur sirf ek do number bilkul alag nikle.
Mean/Avg=> sum of.div
Mode=? Most repeate value
Median=? Middle value,1,2,3,4,5,6 = (3+4/2)3.5
STD=> it finds which value how far near or away to mean/avg. = sigma data square/n - (sigma data square/n)**

IQR Method:.

import pandas as pd
data = {
    "value":[1,2,3,4,5,6,7,8,10,80],
    "id":[100,200,300,400,500,60000,600,700,900,800]
}
df = pd.DataFrame(data)
print(df.describe())

Q1 = df['value'].quantile(0.25)
Q3 = df['value'].quantile(0.75)
IQR = Q3-Q1
print(IQR)    #10

lower = Q1-1.5*IQR     #33
upper = Q3+1.5*IQR     #76

outlier = df[(df['value']<lower)|(df['value']>upper)]
print(outlier)

print("\n\n")

Q1 = df['id'].quantile(0.25)
Q3 = df['id'].quantile(0.75)
IQR = Q3-Q1
# print(IQR)   

lower = Q1-1.5*IQR     
upper = Q3+1.5*IQR   


outliers = df[(df['id']<lower)|(df['id']>upper)]
print(outliers)


import pandas as pd
data = pd.DataFrame({
    'id':[2,4,6,450,8,10],
    "value":[7000,5000,6000,10,10000,8000]
})
Q1 = data['id'].quantile(0.25)
Q3 = data['id'].quantile(0.75)
IQR = Q3-Q1
# print(IQR)
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
outliers = data[(data['id']<lower)|(data['id']>upper)]
print(outliers)
print('\n\n')
Q1 = data['value'].quantile(0.25)
Q3 = data['value'].quantile(0.75)
IQR = Q3-Q1
# print(IQR)
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
outliers = data[(data['value']<lower)|(data['value']>upper)]
print(outliers)


# Z-Score Method:.

# Most values exist around mean other values are outliers.
# it use to measure value's distance from Mean/Avg,(both how Far or Near)
# if a value > 3 outlier. 
# if a value < 2 normal value.
# Formula=> zscore = data-mean/std

import pandas as pd
data = {
    "id":[10, 12, 11, 13, 12, 14, 100, 15, 11, 12, 13, 150, 14, 12, 13]
}
df = pd.DataFrame(data)
mn = df['id'].mean()
stdd = df['id'].std()                #Formula:. (data - mean) / std
z_score = (df['id']-mn)/stdd
print(z_score)                       #150 is an outlier.


import pandas as pd
data = {
    "id":[10, 12, 11, 13, 12, 14, 100, 15, 11, 12, 13, 150, 14, 12, 13]
}
df = pd.DataFrame(data)

Q1 = df['id'].quantile(0.25) 
Q3 = df['id'].quantile(0.75)

IQR = Q3-Q1

lower = Q1-1.5*IQR
upper = Q3+1.5*IQR

outlier = df[(df['id']<lower) | (df['id']>upper)]
print(outlier)

#vs

import pandas as pd
data = {
    "id":[10, 12, 11, 13, 12, 14, 19, 15, 11, 12, 13, 150, 14, 12, 13]
}
df = pd.DataFrame(data)
mn = df['id'].mean()
stdd = df['id'].std()
z_score = (df['id']-mn)/stdd
print(z_score)

import pandas as pd
data = pd.read_csv(r"D:\mv1.csv")
df = pd.DataFrame(data)

Q1 = df['days_on_platform'].quantile(0.25)
Q3 = df['days_on_platform'].quantile(0.75)
IQR = Q3-Q1

lower = Q1-1.5*IQR
upper = Q3+1.5*IQR

outliers = df[(df['days_on_platform']<lower) | (df['days_on_platform']>upper)]
print(outliers.head(50))

print(df['days_on_platform'].max())
print(df['days_on_platform'].min())


remove outlier if by mistake entry in dataset:.

import pandas as pd
data = {
    "id":[10, 12, 11, 13, 12, 14, 19, 15, 11, 12, 13, 150, 14, 12, 13]
}
df = pd.DataFrame(data)
Q1 = df["id"].quantile(0.25)
Q3 = df["id"].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR

rem = df[(df["id"]>=lower) & (df["id"]<=upper)]
print(rem)

Cap-Clip:. manage outliers.

import pandas as pd
data = {
    "id":[ 13, 150, 14, 12, 13]
}
df = pd.DataFrame(data)
Q1 = df["id"].quantile(0.25)
Q3 = df["id"].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR

df['id'] = df['id'].clip(lower,upper)
print(lower)
print(upper)
print(df)

import pandas as pd
data = {
    "id":[ 13, 150, 14, 12,200,11,10,15]
}
df = pd.DataFrame(data)
Q1 = df["id"].quantile(0.25)
Q3 = df["id"].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR

df['id_capped'] = df['id'].clip(lower,upper)
print(lower)
print(upper)
print(df)

IQR and Z-score
del outliers and manage outliers by cap clip



vi) CORRECT INCONSISTENCIES:

case sensitive:.
import pandas as pd
data = {
    "country": ["PAK", "pakistan", "Pakstan", "USA", "Usa", "U.S.A"],
    'name':['subhan','alii','malik','hassan','asad','abdullah'],
    "gender": ["Male", "male", "MALE", "Female", "female", "Fmale"],
    "department": ["IT", "it", "I.T", "Hr", "hR", "human resource"]
}
df = pd.DataFrame(data)
df['gender'] = df["gender"].str.lower()
df['name'] = df["name"].str.upper()
df['department'] = df["department"].str.title()  #human resource -> Human Resource
print(df)

'''


#DATA PROCESSING:::...

#01: FEATURE TRANSFORMATION:

# i) Scaling (Standardize/normalize data):
'''Scaling means small and big values adjust in at same unit(0.0,0.25 etc)meaning will be same in backend just scaling.
age:20,22 and #salary:15000,20000 => salary's values are big therefore model ignore age values and priority salary(big)

# i) Normalization:
it use when data clean without outliers.(scal b/w 0 and 1)

import pandas as pd
data = {
    "id":[24,26,28],
    "value":[15000,20000,25000]
}                                                  #Formula:. data-min / max-min
df = pd.DataFrame(data)
normal = (df-df.min())/(df.max()-df.min())
print(normal)


# ii) Standardization:
it use freely with outliers:.

import pandas as pd
data = {
    "id":[24,26000,28],
    "value":[15000,20000,25000]
}                                                  
df = pd.DataFrame(data)
normal = (df-df.mean())/df.std()
print(normal.round(2))



import pandas as pd
data = {
    "id":[2,6,8,100,10,2,6,8,10,10,2,6,8,10,10,2,6,8,10,10],
    "value":[1000,1002,1010,2,1020,1000,1002,1010,1002,1020,1000,1002,1010,1002,1020,1000,1002,1010,1002,1020]
}
df = pd.DataFrame(data)

Q1 = df['id'].quantile(0.25)
Q3 = df['id'].quantile(0.75)

IQR = Q3-Q1

lower = Q1-1.5*IQR
upper = Q3+1.5*IQR

out = df[(df['id']<lower) | (df['id']>upper)]
print(out)

mn = df['value'].mean()
stdd = df["value"].std()
zscore = (df["value"]-mn)/stdd
print(zscore)

Handle:.

Q1 = df['id'].quantile(0.25)
Q3 = df['id'].quantile(0.75)

IQR = Q3-Q1

lower = Q1-1.5*IQR
upper = Q3+1.5*IQR

out = df[(df['id']>lower) & (df['id']<upper)]
print(out)



# ii: Encode Categorical Variables:
It converts text data into computer or model language:

#i) One-Hot Encoding:.
one-hot is independent cover overall data.

import pandas as pd
data =  {
    'name':["Subhan","Malik","Alii","Sana","Anas","Alizay"],
    "id" :[20,23,25,27,28,29],
    "gender":["male","male","male","female","male","female"],
    "salary":[18000,12000,16000,15000,20000,10000]
}
df =pd.DataFrame(data)
a = pd.get_dummies(df,columns=['name'],dtype=int)
print(a)

Label 'vs' One-hot Encoding:
                    Label use if data in sort form small medium large and one-hot is independent cover overall.



#ii) Label Encoding:
import pandas as pd
data =  {
    'name':["Subhan","Malik","Alii","Sana","Anas","Alizay"],
    "id" :[20,23,25,27,28,29],
    "gender":["male","male","male","female","male","female"],
    "salary":[18000,12000,16000,15000,20000,10000]
}
df = pd.DataFrame(data)

a = df['gender'].map({'male':1,'female':0})      #map => use for only given to categories 'm'or'f'.
print(a)

df['name'] = df['name'].astype('category').cat.codes   #cat.codes use when we have different unique text that different to each other.
print(df)

df["gender"] = df['gender'].map({'male':1,'female':0})
df['name'] = df['name'].astype('category').cat.codes
print(df)



#Mathematical Transformations
#when apply mathematical operations use numpy.


import pandas as pd
import numpy as np
data = {
    "salary":[70000,50000,30000],
    "price":[2000,1500,4500]
}
df = pd.DataFrame(data)
df['salary'] = np.log1p(df["salary"])
df['price'] = np.log1p(df["price"])
print(df)


import pandas as pd
import numpy as np
data = {
    "salary":[70000,50000,30000],
    "price":[2000,1500,4500]
}
df = pd.DataFrame(data)
df['salary'] = np.sqrt(df["salary"])
df['price'] = np.sqrt(df["price"])
print(df)

import pandas as pd
import numpy as np
data = {
    'salary':[10000,20000,50000]
}
df = pd.DataFrame(data)
df["salary"] = np.log10(df['salary'])
df["salary"] = np.log1p(df['salary'])
print(df)

import pandas as pd
import numpy as np
data = {
    'salary':[10000,20000,50000]
}
df = pd.DataFrame(data)
df['salary'] = 1/ df['salary']
print(df)

Discretization/Binning

import pandas as pd
data = {
    'age':[12,18,37,45,60]
}
df = pd.DataFrame(data)
bins = [0,18,30,60]
des = ['chlid','young','old']

df['age_col'] = pd.cut(df['age'],bins=bins,labels=des)
print(df)



import pandas as pd
data = {
    "name":[2,10,15,20,25,30,40,50,70]
}
df = pd.DataFrame(data)
bins = [0,15,20,40,100]
lables = ['chlid','adult','young','old']
df['name'] = pd.cut(df['name'],bins=bins,labels=lables)
print(df)



# 03: Integration: (total sum of accumulation, multiple datasets combine to each other)


import pandas as pd
data1 = pd.read_csv(r"D:\a.csv")
data2 = pd.read_csv(r"D:\a1.csv")
a = pd.concat([data1,data2],axis=1)
print(a)

import pandas as pd
data1 = pd.DataFrame({
    'id':[2,5,6],
    'name':["Subhan","Alii","Malik"]
})
data2 = pd.DataFrame({
    'id':[2,4,6],
    "marks":[21,10,20]
})
import pandas as pd
data3 = pd.DataFrame({
    'id':[2,4,6],
    'fname':["Subhan","Alii","Malik"]
})

data4 = pd.DataFrame({
    'id':[2,4,6],
    "grade":[21,10,20]
})
a = pd.concat([data1,data2,data3,data4],axis=1)
print(a)



Two datasets:.
import pandas as pd
data1 = pd.DataFrame({
    'id':[2,5,6],
    'name':["Subhan","Alii","Malik"]
})

data2 = pd.DataFrame({
    'id':[2,4,6],
    "marks":[21,10,20]
})
a = pd.merge(data1,data2,on='id',how='inner')   #only match values in both datasets
b = pd.merge(data1,data2,on='id',how='left')      #left is first datset
c = pd.merge(data1,data2,on='id',how='right')       #right is 2nd datset
d = pd.merge(data1,data2,on='id',how='outer')         #union ok!
print(a)
print(b)
print(c)
print(d)


#Multiple Datasets:.
import pandas as pd
data1 = pd.DataFrame({
    'id':[2,5,6],
    'name':["Subhan","Alii","Malik"]
})
data2 = pd.DataFrame({
    'id':[2,4,6],
    "marks":[21,10,20]
})
import pandas as pd
data3 = pd.DataFrame({
    'id':[2,4,6],
    'fname':["Subhan","Alii","Malik"]
})

data4 = pd.DataFrame({
    'id':[2,4,6],
    "grade":[21,10,20]
})
a = data1.merge(data2,on='id',how='inner')\
    .merge(data3,on='id',how='inner')\
    .merge(data4,on='id',how='inner')
print(a)



#04: Ruduction / Optimization:

drop unnecessary columns:
import pandas as pd
data = {
    'name':['subhan','alii','malik'],
    'id':[12,34,32],
    'sub':['phy','che','maths']
}
df = pd.DataFrame(data)
df = df.drop(columns=['id','name'])
print(df)

import pandas as pd
data = pd.read_csv(r"E:\TRIALS.csv")
df = pd.DataFrame(data)

df = df.drop(columns=['DATE'])
print(df)
print(df.columns)

# chnage datatype from big to small (only int and float) e.g (1,5000 is wrong = 15000)
# save memory and make data optimize and fast and other auto else

import pandas as pd
data = pd.read_csv(r"E:\TRIALS.csv")
df = pd.DataFrame(data)
print(df.info())
df['TOTAL NUMBER OF PLAYERS'] = pd.to_numeric(df['TOTAL NUMBER OF PLAYERS'],downcast='integer') #before 180+byte - after 166+byte
print(df)
print(df.info())

import pandas as pd
data = pd.read_csv(r"D:\mv1.csv")
df = pd.DataFrame(data)
print(data)
print(data.info())

df['id'] = pd.to_numeric(df['id'],downcast='integer')  #273kb+ to 244kb+ bytes.
print(df)
print(df.info())

# convert string to category: only (male/female, yes/no, True/False)

import pandas as pd
data = {
    'gender':['male','male','female','male','female'],
    'id':['yes','no','no','yes','no']
}
df = pd.DataFrame(data)
df['gender'] = df['gender'].astype('category')
df['id'] = df['id'].astype('category')
print(df)
print(df.info())

# 05: Validation (data cleaning already done but pending...)

#Feature Selection:.
import pandas as pd
data = {
    'engine_size': [100, 125,120, 200, 250, 300, 350, 400],
    'weight': [90, 100, 120, 150, 170, 190, 210, 230],
    'mileage': [70, 65, 60, 50, 45, 40, 35, 30],
    'horsepower': [10, 12, 15, 18, 22, 25, 28, 32],
    'price': [80000, 95000, 115000, 140000, 165000, 190000, 215000, 240000]
}
df = pd.DataFrame(data)
a = df.corr()
b = a['weight'].sort_values(ascending=False)
print(b)'''



# print(data.isnull().sum()/len(data)*100)    #percentage



import pandas as pd
data = {
    "name":['Subhan',"Alii","Malik"],
    "rollno":[1,2,3]
}
df = pd.DataFrame(data)              #add a column
df['value'] = df['rollno'].mean().astype(int)

print(df)


categorical_cols = data.select_dtypes(include=['object', 'category']).columns   #add select only categorical values



#VIPPP
# int8	-128 to 127
# int16	-32,768 to 32,767
# int32	-2B to 2B
# int64	very large