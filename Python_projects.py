#PYTHON Mini Calculator PROJECT:

#Simple Analogy:
#Data Science = Full hospital system (doctors, labs, medicines, Medical Departments, surgical units, administration)
#Machine Learning = Just the surgical unit — advanced, powerful, but focused.

'''def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mult(a,b):
    return a*b

def div(a,b):
    return a/b

def clos(a,b):
    return a//b

def percent(a,b):
    return (a/b)*100

def fisad(a,b):
    return (a*b)/100

print(" Please Select Operators: \n",
      "1.Addition\n",
      "2.Substraction\n",
      "3.Multiply\n",
      "4.Division\n",
      "5.Closest value\n",
      "6.Percentage\n",
      "7.Fisad")
print(" ")
select = int(input("Please Select:. 1,2,3,4,5,6,7: "))
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if select == 1:
    print("Sum of two values is: ",add(num1,num2))
elif select == 2:
    print("Substract of two values is: ",sub(num1,num2))
elif select == 3:
    print("Multiply of two values is: ",mult(num1,num2))
elif select == 4:
    if 2!=0:
        print("Division of two numbers is: ",div(num1,num2))
    else:
        print("Zero Divion error!")
elif select == 5:
    print("Closest values of two divide numbers is: ",clos(num1,num2))
elif select == 6:
    print("Percentage of two numbers is: ",percent(num1,num2))
elif select == 7:
    print("Fisad of two numbers is: ",fisad(num1,num2))
else:
    print("Invalid Operator!")'''


#PYTHON Mini GAME PROJECT:

'''import random
user = input("Please choose: rock,paper or scissor: ").lower()
choices = ("rock","paper","scissor")
computer = random.choice(choices)
print(" ")
print(f"You choose: {user}")
print(f"Computer choose: {computer}")
print(" ")
if (user == "rock" and computer == "scissor"):
    print("You won")
elif (user == "scissor" and computer == "paper"):
    print("You won")
elif (user == "paper" and computer == "rock"):
    print("You won")
elif user == computer:
    print("It's Tie!")
else:
    print("Computer won!")
a = str(input("ENTER: "))
print(a)'''

#PYTHON Mini Voting Machine PROJECT:

'''gender = input("Please enter your gender male/female: ").lower()
age = int(input("Enter age for male 18 and women 20 yrs old: "))
citizen = input("Enter your country: ").capitalize()
print(" ")
print(f"Your gender is: {gender}")
print(f"Your age is: {age}")
print(f"Your citizenship is: {citizen}")
print(" ")

if gender == "male":
    if age >= 18:
        if citizen == "Pakistan" or citizen == "Pakistani" or citizen == "Oversees Pakistani":
            print("You are eligible for vote!")
        else:
            print("Only Pakistani citizens can elect vote.")
    else:
        print("Age must be 18 or above for, male!")

elif gender == "female":
    if age >= 20:
        if citizen == "Pakistan" or citizen == "Pakistani" or citizen == "Oversees Pakistani":
            print("You are eligible for vote")
        else:
            print("Only Pakistani citizens can elect vote.")
    else:
        print("Age must be 20 or above for, female.")
else:
    print("Please enter right gender: male/female")


DIGITAL CLOCK PROJECT:.

import tkinter as tk    #module library
from time import strftime    #strftime => current time and date

root = tk.Tk()     #create wiindow where show digital clock
root.title("Digital Clock")    #title of project/window

def time():
    string = strftime("%H:%M:%S %p \n %d/%m/%y")
    label.config(text=string)
    label.after(1000,time)

label = tk.Label(root, font=("calibri", 50, 'bold'),background='orange', foreground='white')
label.pack(anchor='center')

time()

root.mainloop()


import tkinter as tk
from time import strftime

root = tk.Tk()
root.title("Digital Clock")

def time():
    string = "Time: "+strftime("%I:%M:%S") + "\nDate: "+strftime("%d/%m/%y")
    label.config(text=string)
    label.after(1000,time)
label = tk.Label(root,font=('calibri',80,'bold'),background="#0f0f0f",foreground="#00FFCC")
label.pack(anchor='center')

time()
root.mainloop()


import time

# Lyrics list
lyrics = [
    
    "Main ab ku hosh mein ata nhi?",
    "Sukoon yh dil ku pata nhi?",
    "Kyu toroun khud sy jo thy wady.",
    "K ab yh Ishq nibhana nhi.",
    "Mein moroun tum sy jo yh Chehra.",
    "Dubara nazar milana nhi.",
    "Yeh Dunya janay mera dard.",
    "Tjhy yeh nazar ku Ata nhi.",
    "SONYA YHU TERA SHARMANA.",
    "MERI JAN NA LE LY.",
    "KAAN K PICHY ZULFF CHUPANA MERI JAN KYA KEHNY.",
    "ZALIMA TOBA TERA NAKHRA ISKY WAAR KYA KEHNYYYY!",
    "JEEEEEEEnA muhaal mera tera binaa, Sary nashy bekaar.",
    "TERI ANKHY K SIWWA."
]

delays = [2.0,1.8,2.1,2.4,1.7,2.0,1.9,2.2,1.8,2.0,1.7,2.3,2.5,2.1]

def type_lyrics(line):
    for char in line:
        print(char, end="", flush=True)
        time.sleep(0.04)  
    print()  

# Main program
print(" ❤️ One Message for Youuuuuuuu!\n")
time.sleep(1.5)

for i, line in enumerate(lyrics):
    type_lyrics(line)
    time.sleep(delays[i])

print("\n✨ Only for One FVRT PERSON 'DEAR SARMAD!' ✨")



#PAYMENT QrCode:.

# import qrcode

# ssid = "SubhanNet3026650999"
# password = "786subhan"
# security = "WPA2 PSK"

# wifi_data = f"WIfI:P:{password};T:{security};S:{ssid}"

# qr = qrcode.make(wifi_data)
# qr.save('wifi_qr.png')
# qr.show()



# import qrcode

# id = "UCOHqqFVoJn3tQV2AQ-qHFTA"
# yt_link = f"https://www.youtube.com/channel/{id}"

# qr = qrcode.make(yt_link)
# qr.save("link_qr.png")
# qr.show()


# import qrcode

# email = "maliksubahn789z@gmail.com"
# id = f"https://mail.google.com/mail/u/0/#inbox{email}"      #VIP
# qr = qrcode.make(id)
# qr.save("id_qr.png")
# qr.show()

# import qrcode
# link = "https://app.awferalms.com/student/course/817b64e0-eb7e-446a-8f9c-c4ab276f461b/view"
# qr = qrcode.make(link)
# qr.save("link_qr.png")
# qr.show()

import os
import shutil

# Purane config folder ko delete karo
if os.path.exists("config"):
    shutil.rmtree("config")

from instabot import Bot

bot = Bot()
bot.login(username="malikxad_a", password="1227760")
bot.follow("moazzam2565")
'''
#--------------------------------------------------



'''
import pandas as pd
data = pd.read_csv(r"D:\mv1.csv")
# print(data.columns)    #['id', age, 'gender', 'income', days_on_platform, 'city','purchases'],
# print(data.info())     
# print(data.isnull().sum())            #age and days_on_platform are missing values

# print(data['age'].max())                      #50
# print(data['age'].min())                      #10

# print(data['days_on_platform'].max())         #111  
# print(data['days_on_platform'].min())         #1

data['days_on_platform'] = data['days_on_platform'].fillna(data['days_on_platform'].mean()).astype(int)
data['age'] = data['age'].interpolate().round(0).astype(int)
print(data)
data.to_csv(r"D:\mvv1.csv",index=False)


import pandas as pd
data = pd.read_csv(r"D:\mv2.csv")
# print(data.columns)
# print(data.isnull().sum())        #test preparation course

data['test preparation course'] = data['test preparation course'].fillna('none')
data['test preparation course'] = data['test preparation course'].fillna('complete')
data['test preparation course'] = data['test preparation course'].fillna('none')
data['test preparation course'] = data['test preparation course'].fillna('compelete')
print(data)
data.to_csv(r"D:\mvv2.csv",index=False)


import pandas as pd
data = pd.read_csv(r"D:\mv3.csv")
# print(data.columns)         # o'Category', n'Price', f'Rating', o'Stock', n'Discount
# print(data.info())
# print(data.isnull().sum())

# print(data['Price'].max())      #9999
# print(data['Price'].min())      #102

# print(data['Rating'].max())       #4.99
# print(data['Rating'].min())       #1.00

# print(data['Discount'].max())     #49
# print(data['Discount'].min())     #0

# data['Category'] = data['Category'].bfill()
# data['Price'] = data['Price'].interpolate().round().astype(int)
# data['Rating'] = data['Rating'].fillna(data['Rating'].mean()).round(2).astype(float)

# data['Stock'] = data['Stock'].fillna(data['Stock'].mode()[0])    
# # #or
# # data['Stock'] = data['Stock'].bfill()

# data['Discount'] = data['Discount'].fillna(data['Discount'].mean()).astype(int)
# print(data)
# data.to_csv(r"D:\mvv3.csv")


import pandas as pd
data = pd.read_csv(r"D:\mv4.csv")       #10,000
print(data.columns)    # o'Group', o'Customer_Segment', f'Sales_Before', f'Sales_After', 
                       f'Customer_Satisfaction_Before', f'Customer_Satisfaction_After',o'Purchase_Made

print(data.info())
print(data['Group'].value_counts())

print(data['Sales_Before'].max())       #545.42
print(data['Sales_Before'].min())       #24.85

print(data['Sales_After'].max())          #818.21
print(data['Sales_After'].min())          #32.41
 
print(data['Customer_Satisfaction_Before'].max())    #100.0
print(data['Customer_Satisfaction_Before'].min())    #22.20

print(data['Customer_Satisfaction_After'].max())     #100.0
print(data['Customer_Satisfaction_After'].min())     #18.22

data['Group'] = data['Group'].fillna(data['Group'].mode()[0])
data['Customer_Segment'] = data['Customer_Segment'].bfill()
data['Sales_Before'] = data['Sales_Before'].interpolate().round(2).astype(float)
data['Sales_After'] = data['Sales_After'].interpolate().round(2).astype(float)
data['Customer_Satisfaction_Before'] = data['Customer_Satisfaction_Before'].fillna(data['Customer_Satisfaction_Before'].mean()).round(2).astype(float)
data['Customer_Satisfaction_After'] = data['Customer_Satisfaction_After'].fillna(data['Customer_Satisfaction_After'].mean()).round(2).astype(float)
data['Purchase_Made'] = data['Purchase_Made'].fillna('Not Feedback')
print(data)
data.to_csv(r"D:\mvv4")


import pandas as pd
data = pd.read_csv(r"D:\mv5.csv")
# print(data.info())

# p=(data.columns[data.isnull().any()])   #or  p=(data.dtypes[data.isnull().any()]) 
# print(p)                                #these 3 lines of must be use in every messy dataset.
# print(len(p))

#LotFrontage', 'Alley', 'OverallQual', 'MasVnrType', 'MasVnrArea',     
       #'BsmtQual', 'BsmtCond', 'BsmtExposure', 'BsmtFinType1', 'BsmtFinType2',
       #'GarageFinish', 'GarageQual', 'GarageCond', 'PoolQC', 'Fence',
       #'MiscFeature'


#01.
# print(data['LotFrontage'].max())          #313
# print(data['LotFrontage'].min())          #21
data['LotFrontage'] = data['LotFrontage'].fillna(data['LotFrontage'].mean()).astype(int)
# print(data['LotFrontage'].head(10))            #to check only which one column do clean.

#02.
# print(data['Alley'].value_counts())   #for object :#Grvl 50 : Pave 41
# data['Alley'] = data['Alley'].fillna('Pave')  #manual in excel
# print(data['Alley'])


#03.
# print(data['OverallQual'].max())       #10
# print(data['OverallQual'].min())       #1
data['OverallQual'] = data['OverallQual'].interpolate().round(0).astype(int)
# print(data['OverallQual'])

#04.
# print(data['MasVnrType'].value_counts())
data['MasVnrType'] = data['MasVnrType'].fillna('BrkCmn')
# print(data['MasVnrType'].head(20))

#05.
# print(data['MasVnrArea'].max())          #1600
# print(data['MasVnrArea'].min())          #0
data['MasVnrArea'] = data['MasVnrArea'].fillna(data['MasVnrArea'].mean()).round(0).astype(int)
# print(data['MasVnrArea'].head(20))

#06.
# print(data['BsmtQual'].value_counts())
data['BsmtQual'] = data['BsmtQual'].fillna('Fa')
# print(data['BsmtQual'].head(20))

#07.
# print(data['BsmtCond'].value_counts())
data['BsmtCond'] = data['BsmtCond'].fillna('Po')
# print(data['BsmtCond'].head(20))

#08.
# print(data['BsmtExposure'].value_counts())
data['BsmtExposure'] = data['BsmtExposure'].fillna('Mn')
# print(data['BsmtExposure'].head(20))

#09.
# print(data['BsmtFinType1'].value_counts())
data['BsmtFinType1'] = data['BsmtFinType1'].fillna('LwQ')
# print(data['BsmtFinType1'].head(20))

#10.
# print(data['BsmtFinType2'].value_counts())
data['BsmtFinType2'] = data['BsmtFinType2'].fillna('GLQ')
# print(data['BsmtFinType2'].head(20))

#11.
# print(data['GarageFinish'].value_counts())
data['GarageFinish'] = data['GarageFinish'].fillna('Fin')
# print(data['GarageFinish'].head(20))

#12.
# print(data['GarageQual'].value_counts())
data['GarageQual'] = data['GarageQual'].fillna('Po')
# print(data['GarageQual'].head(20))

#13.
# print(data['GarageCond'].value_counts())
data['GarageCond'] = data['GarageCond'].fillna('Ex')
# print(data['GarageCond'].head(20))

#14.
# print(data['PoolQC'].value_counts())
data['PoolQC'] = data['PoolQC'].bfill()
data['PoolQC'] = data['PoolQC'].ffill()
# print(data['PoolQC'])

#15.
# print(data['Fence'].value_counts())
data['Fence'] = data['Fence'].fillna('MnWw')
# print(data['Fence'].head(20))

#16.
# print(data['MiscFeature'].value_counts())
data['MiscFeature'] = data['MiscFeature'].ffill()
data['MiscFeature'] = data['MiscFeature'].bfill()
# print(data['MiscFeature'].head(50))
print(data)
data.to_csv(r"D:\mvv5.csv")

import pandas as pd
data = pd.read_csv(r"D:\mvv5.csv")
# print(data.isnull().sum())
print(data.dtypes[data.isnull().any()])
print(data['Alley'].isnull().sum())

#DUPLICATES:.
import pandas as pd
data = pd.read_csv(r"D:\hd1.csv")
print(data.info())
print(data.duplicated().sum())
data = data.drop_duplicates()
print(data)
data.to_csv(r"D:\hd1.csv")
'''

#Data pre-processing and Data processing 'Projects' :

# import pandas as pd
# data = pd.read_csv(r"D:\1.csv")
# print(data.columns)                            #Transaction ID, 'Item', 'Quantity', 'Price Per Unit', 'Total Spent',
                                               #'Payment Method', 'Location', 'Transaction Date'
# print(data.info())
# print(data.isnull().sum())


#VVVVVVVVVVVIIIIIIIIIPPPPP:.
#When given column is numeric but some values are written as "Unknown" they create problemetic errors.
# data['Quantity'] = pd.to_numeric(data['Quantity'],errors='coerce')
# print(data)

#When given column(s) is numeric but some values are written as "Unknown" they create problemetic errors.
# cold = ['Quantity', 'Price Per Unit', 'Total Spent']
# data = data[cols].apply(pd.to_numeric,errors='coerce')
# print(data)

# data['ef'] = data['ef'].mask(data['ef']<0,np.nan)   #its use -ve values to Nan

# import pandas as pd
# import numpy as np
# data = {
#     "value":[2,4,6,8,'Error',-10]
# }
# df = pd.DataFrame(data)
# df['value'] = pd.to_numeric(df['value'],errors='coerce')
# df['value'] = df['value'].mask(df['value']<0,np.nan)
# df['value'] = df['value'].fillna(df['value'].mean()).astype(int)
# print(df)


# data['Item'] = data['Item'].bfill()

# data['Quantity'] = data['Quantity'].fillna(4)

# data['Price Per Unit'] = data['Price Per Unit'].bfill()

# data['Total Spent'] = data['Total Spent'].fillna(
#     pd.Series(range(1,1+len(data['Total Spent'])))
# )

# data['Payment Method'] = data['Payment Method'].ffill()

# data['Location'] = data['Location'].ffill()

# data['Transaction Date'] = data['Transaction Date'].fillna('21/03/2023')
# print(data.head(20))
# data.to_csv(r"D:\11.csv",index=False)


# import pandas as pd
# data = pd.read_csv(r"D:\6.csv")
# print(data.duplicated().sum())
# data = data.drop_duplicates()
# print(data)
# data.to_csv(r"D:\66.csv",index=False)



# import pandas as pd
# data = pd.read_csv(r"D:\7.csv")
# print(data.columns)   #Transaction ID, 'Item', 'Quantity', 'Price Per Unit', 'Total Spent',
      # 'Payment Method', 'Location', 'Transaction Date'

# print(data.info())
# print(data.isnull().sum())

#01:
# print(data['Item'].head(20))
# print(data['Item'].value_counts())     #which each values how much existing.
# data['Item'] = data['Item'].fillna('Tea').astype(str)
# print(data['Item'].head(12))

#02:
# print(data['Quantity'].value_counts())
# data['Quantity'] = pd.to_numeric(data['Quantity'],errors='coerce')
# data['Quantity'] = data['Quantity'].fillna(data['Quantity'].mean()).astype(int)

#03:
# print(data['Price Per Unit'].value_counts())
# data['Price Per Unit'] = pd.to_numeric(data['Price Per Unit'],errors='coerce')
# data['Price Per Unit'] = data['Price Per Unit'].fillna(data['Price Per Unit'].median())

#04:
# print(data['Total Spent'].value_counts())
# data['Total Spent'] = pd.to_numeric(data['Total Spent'],errors='coerce')
# data['Total Spent'] = data['Total Spent'].fillna(data['Total Spent'].mean()).round(1)
# print(data['Total Spent'].head(20))

#05:
# print(data['Payment Method'].value_counts())
# print(data['Payment Method'].isnull().sum())
# data['Payment Method'] = data['Payment Method'].ffill()

#06:
# print(data['Location'].value_counts())
# data['Location'] = data['Location'].bfill()

#07:
# print(data['Transaction Date'].value_counts())
# data['Transaction Date'] = pd.to_datetime(data['Transaction Date'],errors='coerce')
# data['Transaction Date'] = data['Transaction Date'].fillna(data['Transaction Date'].mode()[0])
# print(data)
# data.to_csv(r"D:\77.csv",index=False)


#Duplicates:
# import pandas as pd

# data = {
#     "CustomerID": [101, 102, 103, 101, 102, 104, 101],
#     "Name": ["Ahmed", "Sara", "Ali", "Ahmed", "Sara", "Zain", "Ahmed"],
#     "City": ["Lahore", "Karachi", "Islamabad", "Lahore", "Karachi", "Multan", "Lahore"],
#     "Purchase": [5000, 7000, 6000, 5000, 7000, 8000, 2000]
# }
# df = pd.DataFrame(data)
# # print(df.duplicated().sum())
# df = df.drop_duplicates(keep='first')
# print(df)


#OUTLIERS:
#IQR method useful for small datasets but minimum values must be contain are 20-30.
#"ERROR" to Nan =>  pd.to_numeric(data['Age'],errors='coerce)
#if -ve values not possible then -ve or 0 convert Nan by => data['Age'].mask(data['Age']<=0,np.nan)
#fillup all Nan
#detect outliers by zscore method
#manage outliers by multiple ways:
                                  #remove (data['Age']>lower & (data['Age]<upper))  if IQR
                                  #remove (data['Age']>3 & (data['Age]<-3)) if zscore use
                                  #convert outliers to Nan (.loc):
                                          #convert (data['Age']<lower | (data['Age]>upper))  if IQR
                                          #convert (data['Age']<3 | (data['Age]>-3)) if zscore use
                                  #CapClip method(zscore)


# import pandas as pd
# import numpy as np
# data = {
#     "Age": [25, 130, 26, 120, 24, 23, 0, -10,25, 30, 26, 20, 24, 23,25, 30, 26, 20, 24, 23]
# }
# df = pd.DataFrame(data)
# df['Age'] = df['Age'].mask(df['Age']<=0,np.nan)
# df['Age'] = df['Age'].fillna(df['Age'].mean()).astype(int)

# Q1 = df['Age'].quantile(0.25)
# Q3 = df['Age'].quantile(0.75)

# IQR = Q3-Q1
# lower = Q1-1.5*IQR
# upper = Q3+1.5*IQR
# outliers = df[(df['Age']<lower) | (df['Age']>upper)]

# df.loc[(df['Age']<lower) | (df['Age']>upper),"Age"] = np.nan
# df['Age'] = df['Age'].fillna(df['Age'].mean()).astype(int)  #outliers deteck kr k np.nan mein then nan to fillup

# outliers = df[(df['Age']>lower) & (df['Age']<upper)]   #outliers direct remove
# df['Age'] = df['Age'].clip(lower,upper)   #outliers compressed as normal values
# print(df) 

'''
import pandas as pd
import numpy as np
data = pd.read_csv(r"D:\8.csv")
# print(data.columns)  #Area,Room,Price(USD)
# print(data.describe())
# print(data.info())

data['Area'] = pd.to_numeric(data['Area'],errors='coerce')
data['Room'] = pd.to_numeric(data['Room'],errors='coerce')
data['Price(USD)'] = pd.to_numeric(data['Price(USD)'],errors='coerce')

data['Area'] = data['Area'].mask(data['Area']<=0,np.nan)
data['Room'] = data['Room'].mask(data['Room']<=0,np.nan)
data['Price(USD)'] = data['Price(USD)'].mask(data['Price(USD)']<=0,np.nan)

data['Area'] = data['Area'].fillna(data['Area'].mean()).astype(int)
data['Room'] = data['Room'].fillna(data['Room'].mean()).astype(int)
data['Price(USD)'] = data['Price(USD)'].fillna(data['Price(USD)'].mean()).round(2).astype(float)

# Q1 = data['Area'].quantile(0.25)
# Q3 = data['Area'].quantile(0.75)
# IQR = Q3-Q1
# lower = Q1-1.5*IQR
# upper = Q3+1.5*IQR
# outliers = data[(data['Area']<lower) | (data['Area']>upper)]
# print(outliers)

Q1 = data['Area'].quantile(0.25)
Q3 = data['Area'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
df = data[(data['Area']>lower) & (data['Area']<upper)]


# Q1 = data['Room'].quantile(0.25)
# Q3 = data['Room'].quantile(0.75)
# IQR = Q3-Q1
# lower = Q1-1.5*IQR
# upper = Q3+1.5*IQR
# outliers = data[(data['Room']<lower) | (data['Room']>upper)]
# print(outliers)

Q1 = data['Room'].quantile(0.25)
Q3 = data['Room'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
df= data[(data['Room']>lower) & (data['Room']<upper)]



# Q1 = data['Price(USD)'].quantile(0.25)
# Q3 = data['Price(USD)'].quantile(0.75)
# IQR = Q3-Q1
# lower = Q1-1.5*IQR
# upper = Q3+1.5*IQR
# outliers = data[(data['Price(USD)']<lower) | (data['Price(USD)']>upper)]
# print(outliers)

Q1 = data['Price(USD)'].quantile(0.25)
Q3 = data['Price(USD)'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
df = data[(data['Price(USD)']>lower) & (data['Price(USD)']<upper)]
print(df)

data.to_csv(r"D:\88.csv",index=False)

# import pandas as pd
# import numpy as np

# data = pd.read_csv(r"D:\8.csv")
# print(data.columns)  #'Area', 'Room', 'Price(USD)'
# print(data.info())
# print(data.describe())

# cols = ['Area', 'Room', 'Price(USD)']
# data[cols] = data[cols].apply(pd.to_numeric,errors='coerce')

# data['Area'] = data['Area'].mask((data['Area']<=0) | (data['Area']>90),np.nan)
# data['Room'] = data['Room'].mask(data['Room']<=0,np.nan)
# data['Price(USD)'] = data['Price(USD)'].mask(data['Price(USD)']<=0,np.nan)

# data['Area'] = data['Area'].fillna(data['Area'].mean()).astype(int)
# data['Room'] = data['Room'].interpolate().astype(int)
# data['Price(USD)'] = data['Price(USD)'].fillna(data['Price(USD)'].mean()).round(2).astype(float)


# #method 1
# Q1 = data['Area'].quantile(0.25)
# Q3 = data['Area'].quantile(0.75)
# IQR = Q3-Q1
# lower = Q1-1.5*IQR
# upper = Q3+1.5*IQR
# data = data[(data['Area']>=lower) & (data['Area']<=upper)]

# #method 2
# Q1 = data['Area'].quantile(0.25)
# Q3 = data['Area'].quantile(0.75)
# IQR = Q3-Q1
# lower = Q1-1.5*IQR
# upper = Q3+1.5*IQR
# data.loc(data['Area']<lower | (data['Area']>upper),"Area") = np.nan
# data['Area'] = data['Area'].fillna(data['Area'].mean()).astype(int)

# #method 3
# Q1 = data['Area'].quantile(0.25)
# Q3 = data['Area'].quantile(0.75)
# IQR = Q3-Q1
# lower = Q1-1.5*IQR
# upper = Q3+1.5*IQR
# data['Area'] = data['Area'].clip(lower,upper)
# print(data)


#VVVVVVVVVVIIIIIIIIIIIIIIIPPPPPPPPPPPPP:.
# import pandas as pd
# import numpy as np
# data = {
#     "Area": [25, 330, 26, 320, 24, 23, 0, 30 ,25, 30, 26, 20, 24, 23,25, 30, 26, 'Nan', 20, -23]
# }
# df = pd.DataFrame(data)

# df['Area'] = pd.to_numeric(df['Area'],errors='coerce')
# df['Area'] = df['Area'].mask(df['Area']<=0,np.nan)

# df['Area'] = df['Area'].fillna(df['Area'].median()).astype(int)

# Q1 = df['Area'].quantile(0.25)
# Q3 = df['Area'].quantile(0.75)
# IQR = Q3-Q1
# lower = Q1-1.5*IQR
# upper = Q3+1.5*IQR
# df = df[(df['Area']>lower) & (df['Area']<upper)]
# print(df)

# Q1 = df['Area'].quantile(0.25)
# Q3 = df['Area'].quantile(0.75)
# IQR = Q3-Q1
# lower = Q1-1.5*IQR
# upper = Q3+1.5*IQR
# df.loc[(df['Area']<lower) | (df['Area']>upper),'Area'] = np.nan
# df['Area'] = df['Area'].fillna(df['Area'].mean()).astype(int)
# print(df)


# Q1 = df['Area'].quantile(0.25)
# Q3 = df['Area'].quantile(0.75)
# IQR = Q3-Q1
# lower = Q1-1.5*IQR
# upper = Q3+1.5*IQR
# df['Area'] = df['Area'].clip(lower,upper).astype(int)
# print(df)
















#Data Pre-Processing Projects :

import pandas as pd
import numpy as np
data1 = pd.read_csv(r"D:\9.csv")
data2 = pd.read_csv(r"D:\10.csv")
data3 = pd.read_csv(r"D:\11.csv")
data4 = pd.read_csv(r"D:\12.csv")
# print(combine.columns)  #CustomerID, Name, Age,,, SaleID,
                        #, 'Product', Price, Quantity
data = data1.merge(data2,on='CustomerID',how='inner')\
            .merge(data3,on='CustomerID',how='inner')\
            .merge(data4,on='CustomerID',how='inner')

cols = ['CustomerID', 'Price', 'Quantity', 'Age', 'SaleID']
data[cols] = data[cols].apply(pd.to_numeric,errors='coerce')
data[cols] = data[cols].mask(data[cols]<=0,np.nan)
data['Age'] = data['Age'].mask((data['Age']<=0) | (data['Age']>=90),np.nan)

data['CustomerID'] = data['CustomerID'].interpolate().astype(int)
data['Price'] = data['Price'].fillna(data['Price'].median()).astype(int)
data['Quantity'] = data['Quantity'].fillna(data['Quantity'].mean()).round(0).astype(int)
data['Age'] = data['Age'].fillna(data['Age'].mean()).astype(int)
data['SaleID'] = data['SaleID'].fillna(data['SaleID'].mean()).astype(int)
data['Name'] = data['Name'].fillna('Ali')

data = data.drop_duplicates(keep='first')

Q1 = data['Price'].quantile(0.25)
Q3 = data['Price'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['Price']<lower) | (data['Price']>upper),"Price"] = np.nan
data['Price'] = data['Price'].fillna(data['Price'].mean()).astype(int)


Q1 = data['CustomerID'].quantile(0.25)
Q3 = data['CustomerID'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['CustomerID']<lower) | (data['CustomerID']>upper),"CustomerID"] = np.nan
data['CustomerID'] = data['CustomerID'].fillna(data['CustomerID'].mean()).astype(int)


Q1 = data['Quantity'].quantile(0.25)
Q3 = data['Quantity'].quantile(0.75)

IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['Quantity']<lower) | (data['Quantity']>upper),"Quantity"] = np.nan
data['Quantity'] = data['Quantity'].fillna(data['Quantity'].mean()).astype(int)


Q1 = data['Age'].quantile(0.25)
Q3 = data['Age'].quantile(0.75)

IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['Age']<lower) | (data['Age']>upper),"Age"] = np.nan
data['Age'] = data['Age'].fillna(data['Age'].mean()).astype(int)


Q1 = data['SaleID'].quantile(0.25)
Q3 = data['SaleID'].quantile(0.75)

IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['SaleID']<lower) | (data['SaleID']>upper),"SaleID"] = np.nan
data['SaleID'] = data['SaleID'].fillna(data['SaleID'].mean()).astype(int)

# print(combine.columns)  #CustomerID, Name, Age,,, SaleID,
                        #, ', Price, Quantity

data['CustomerID'] = pd.to_numeric(data['CustomerID'],downcast='integer')
data['Age'] = pd.to_numeric(data['Age'],downcast='integer')
data['Price'] = pd.to_numeric(data['Price'],downcast='integer')
data['Quantity'] = pd.to_numeric(data['Quantity'],downcast='integer')
data['SaleID'] = pd.to_numeric(data['SaleID'],downcast='integer')

print(data)

data.to_csv(r"D:\100.csv",index=False)

#Validation:.

# import pandas as pd
# data = pd.read_csv(r"D:\100.csv")
# print(data.columns)    #'CustomerID', 'Name', 'Price', 'Quantity', 'Age', 'SaleID'
# print(data.dtypes)
# print(data.isnull().sum())
# print(data.duplicated().sum())
#detect outliers each column
# print(data.memory_usage(deep=True))
'''









'''
#Project:
import pandas as pd
import numpy as np

data1 = pd.read_csv(r"D:\1.csv")
data2 = pd.read_csv(r"D:\2.csv")
data = pd.concat([data1,data2],axis=1)

pd.set_option('future.no_silent_downcasting',True) 
# print(data.columns)   #'Customer ID', 'Category', 'Item', 'Price', 'Quantity', 'Order Total',
                        #'Order Date', 'Payment Method', 'Transaction ID', 'Price Per Unit',   
                        #'Total Spent', 'Location', 'Transaction Date', 'Discount Applied'
# print(data.columns.duplicated().sum())    #5
data = data.loc[:,~data.columns.duplicated()]
data = data.drop(columns=['Order ID'])

#01:
#data['Customer ID'] = data['Customer ID'].replace(['ERROR', 'UNKNOWN', 'N/A', 'NULL'],np.nan)
#data['Customer ID'] = data["Customer ID"].astype(str)
# print(data['Customer ID'].isnull().value_counts())
#data['Customer ID'] = data["Customer ID"].fillna('CUST_08')

# data['Area'] = data['Area'].mask((data['Area']<=0) | (data['Area']>90),np.nan)fs]

#02:
data['Category'] = data['Category'].replace(['ERROR', 'UNKNOWN', 'N/A', 'NULL'],np.nan) # ->agr object column mein 'ERROR' ho convert to nan
col = ['Side Dishes','Main Dishes','Desserts']      #4 lines new for multiple values are fillna at same time
aa = data[data['Category'].isna()].index  
bb = np.random.choice(col, size=len(aa))  
data.loc[aa, 'Category'] = bb

#03:
# print(data['Item'].value_counts())
# print(data['Item'].isnull().sum())
cols = ['Nachos Grande ','Iced Tea','Onion Rings']      #4 lines new for multiple values are fillna at same time
a = data[data['Item'].isna()].index  
b = np.random.choice(cols, size=len(a))  
data.loc[a, 'Item'] = b

#04:
data['Price'] = pd.to_numeric(data['Price'],errors='coerce')
data['Price'] = data['Price'].fillna(data['Price'].mean()).astype(int)
Q1 = data['Price'].quantile(0.25)
Q3 = data['Price'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['Price']<lower) | (data['Price']>upper),'Price'] = np.nan
data['Price'] = data['Price'].fillna(data['Price'].median())

data['Price'] = pd.to_numeric(data['Price'],downcast='integer')


#05:
data['Quantity'] = pd.to_numeric(data['Quantity'],errors='coerce')
data['Quantity'] = data['Quantity'].fillna(data['Quantity'].median()).astype(int)
Q1 = data['Quantity'].quantile(0.25)
Q3 = data['Quantity'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['Quantity']<lower) | (data['Quantity']>upper),'Quantity'] = np.nan
data['Quantity'] = data['Quantity'].fillna(data['Quantity'].median())

data['Quantity'] = pd.to_numeric(data['Quantity'],downcast='integer')


#06:
data['Order Total'] = pd.to_numeric(data['Order Total'],errors='coerce')
data['Order Total'] = data['Order Total'].fillna(data['Order Total'].mean()).astype(int)
Q1 = data['Order Total'].quantile(0.25)
Q3 = data['Order Total'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['Order Total']<lower) | (data['Order Total']>upper),'Order Total'] = np.nan
data['Order Total'] = data['Order Total'].fillna(data['Order Total'].median())

data['Order Total'] = pd.to_numeric(data['Order Total'],downcast='integer')


# 07:
data['Order Date'] = pd.to_datetime(data['Order Date'],errors='coerce',format='%d/%m/%Y')
data['Order Date'] = data['Order Date'].ffill()

#08:
# print(data['Payment Method'].value_counts())
data['Payment Method'] = data['Payment Method'].replace(['ERROR','UNKNOWN','N/A','NULL'],np.nan)
colss = ['Cash','Credit Card','Digital Wallet']      #4 lines new for multiple values are fillna at same time
a = data[data['Payment Method'].isna()].index  
b = np.random.choice(colss, size=len(a))
data.loc[a, 'Payment Method'] = b
# print(data['Payment Method'].value_counts())

#09:
# print(data['Transaction ID'].isnull().sum())     #TXN_6867343
#data['Transaction ID'] = data['Transaction ID'].replace(['UNKNOWN','ERROR','NULL','N/A'],np.nan)
#data['Transaction ID'] = data['Transaction ID'].fillna('TXN_6667323')
#data['Transaction ID'] = data['Transaction ID'].astype(str)

#10:
data['Price Per Unit'] = pd.to_numeric(data['Price Per Unit'],errors='coerce')
data['Price Per Unit'] = data['Price Per Unit'].fillna(data['Price Per Unit'].mean()).round(2).astype(float)
Q1 = data['Price Per Unit'].quantile(0.25)
Q3 = data['Price Per Unit'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['Price Per Unit']<lower) | (data['Price Per Unit']>upper),'Price Per Unit'] = np.nan
data['Price Per Unit'] = data['Price Per Unit'].fillna(data['Price Per Unit'].median()).round(2).astype(float)

data['Price Per Unit'] = pd.to_numeric(data['Price Per Unit'],downcast='float')


#11:
data['Total Spent'] = pd.to_numeric(data['Total Spent'],errors='coerce')
data['Total Spent'] = data['Total Spent'].fillna(data['Total Spent'].mean()).astype(int)
Q1 = data['Total Spent'].quantile(0.25)
Q3 = data['Total Spent'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['Total Spent']<lower) | (data['Total Spent']>upper),'Total Spent'] = np.nan
data['Total Spent'] = data['Total Spent'].fillna(data['Total Spent'].median())

data['Total Spent'] = pd.to_numeric(data['Total Spent'],downcast='integer')


#12:
data['Location'] = data['Location'].replace(['ERROR','N/A','UNKNOWN','NULL'],np.nan)
data['Location'] = data['Location'].ffill()

#13:
data['Transaction Date'] = pd.to_datetime(data['Transaction Date'],errors='coerce',format='%d/%m/%Y')
data['Transaction Date'] = data['Transaction Date'].fillna(pd.Timestamp('27-09-2025'))

#14:
data['Discount Applied'] = data['Discount Applied'].replace(['UNKNOWN','ERROR','N/A','NULL'],np.nan)
data['Discount Applied'] = data['Discount Applied'].ffill()

#All columns:
data = data.drop_duplicates(keep='first')
#validation:
# print(data.info())
# print(data.info())
# print(data.isnull().sum())
#outliers removed
# print(data.duplicated().sum())

#Data processing:.

data['Transaction_day'] = data['Transaction Date'].dt.day
data['Transaction_month'] = data['Transaction Date'].dt.month
data['Transaction_year'] = data['Transaction Date'].dt.year
data['Transaction_dayofweek'] = data['Transaction Date'].dt.dayofweek

data['Order_day'] = data['Order Date'].dt.day
data['Order_month'] = data['Order Date'].dt.month
data['Order_year'] = data['Order Date'].dt.year
data['Order_dayofweek'] = data['Order Date'].dt.dayofweek

#Encoding(one-hot)
obj = data.select_dtypes(include='object')
a = pd.get_dummies(obj,drop_first=True,dtype=int)

num = data.select_dtypes(include='number')
b = (num-num.mean())/num.std()

c=df = pd.concat([a,b],axis=1)
df.to_csv(r"D:\PP_PProject02.csv")


# import pandas as pd
# data = pd.read_csv(r"D:\PPProject02.csv")

# # print(data.head())
# data['Transaction Date'] = pd.to_datetime(data['Transaction Date'],errors='coerce',format='%d/%m/%y')
# data['Transaction Date'] = data['Transaction Date'].fillna(pd.Timestamp('23-09-2024'))

# data['Order Date'] = pd.to_datetime(data['Order Date'],errors='coerce',format='%d/%m/%y')
# data['Order Date'] = data['Order Date'].fillna(pd.Timestamp('23-09-2024'))

# data['Transaction_day'] = data['Transaction Date'].dt.day
# data['Transaction_month'] = data['Transaction Date'].dt.month
# data['Transaction_year'] = data['Transaction Date'].dt.year
# data['Transaction_dayofweek'] = data['Transaction Date'].dt.dayofweek

# data['Order_day'] = data['Order Date'].dt.day
# data['Order_month'] = data['Order Date'].dt.month
# data['Order_year'] = data['Order Date'].dt.year
# data['Order_dayofweek'] = data['Order Date'].dt.dayofweek

# #Encoding(one-hot)
# obj = data.select_dtypes(include='object')
# a = pd.get_dummies(obj,drop_first=True,dtype=int)

# #Scaling(Stndrd)
# strd = data.select_dtypes(include='number')
# b = (strd-strd.mean())/strd.std()

# c = pd.concat([a,b],axis=1)
# print(c.head(10))
'''
















'''
#Project:

import pandas as pd
import numpy as np

data = pd.read_csv(r"D:\4.csv",encoding='latin1',low_memory=False)
# data5 = pd.read_csv(r"D:\5.csv")
# data6 = pd.read_csv(r"D:\6.csv")

pd.set_option("future.no_silent_downcasting",True)     #don't change auto dtypes

# print(data.columns.to_list()) #82-1  #'Id', 'SalePrice', 'Id', 'MSSubClass', 'MSZoning', 'LotFrontage',       
                                #'LotArea', 'Street', 'Alley', 'LotShape', 'LandContour', 'Utilities',   
                                #'LotConfig', 'LandSlope', 'Neighborhood', 'Condition1', 'Condition2',   
                                #'BldgType', 'HouseStyle', 'OverallQual', 'OverallCond', 'YearBuilt',    
                                #'YearRemodAdd', 'RoofStyle', 'RoofMatl', 'Exterior1st', 'Exterior2nd',  
                                #'MasVnrType', 'MasVnrArea', 'ExterQual', 'ExterCond', 'Foundation',     
                                #'BsmtQual', 'BsmtCond', 'BsmtExposure', 'BsmtFinType1', 'BsmtFinSF1',   
                                #'BsmtFinType2', 'BsmtFinSF2', 'BsmtUnfSF', 'TotalBsmtSF', 'Heating',    
                                #'HeatingQC', 'CentralAir', 'Electrical', '1stFlrSF', '2ndFlrSF',        
                                #'LowQualFinSF', 'GrLivArea', 'BsmtFullBath', 'BsmtHalfBath', 'FullBath',
                                #'HalfBath', 'BedroomAbvGr', 'KitchenAbvGr', 'KitchenQual',
                                #'TotRmsAbvGrd', 'Functional', 'Fireplaces', 'FireplaceQu', 'GarageType',
                                #'GarageYrBlt', 'GarageFinish', 'GarageCars', 'GarageArea', 'GarageQual',
                                #'GarageCond', 'PavedDrive', 'WoodDeckSF', 'OpenPorchSF',
                                #'EnclosedPorch', '3SsnPorch', 'ScreenPorch', 'PoolArea', 'PoolQC',
                                #'Fence', 'MiscFeature', 'MiscVal', 'MoSold', 'YrSold', 'SaleType',
                                #'SaleCondition'   

# print(data.info())
# print(data.columns.duplicated().sum())
data = data.loc[:,~data.columns.duplicated()]       #duplicate columns dlt only exist one
# print(data.columns.duplicated().sum())

#01:
data['Id'] = pd.to_numeric(data['Id'],errors='coerce')

Q1 = data['Id'].quantile(0.25)
Q3 = data['Id'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['Id']<lower) | (data['Id']>upper),'Id'] = np.nan
data['Id'] = data['Id'].fillna(data['Id'].mean()).astype(float).round(0)

data['Id'] = pd.to_numeric(data['Id'],downcast='integer')

#02:
data['SalePrice'] = pd.to_numeric(data['SalePrice'],errors='coerce')

Q1 = data['SalePrice'].quantile(0.25)
Q3 = data['SalePrice'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['SalePrice']<lower) | (data['SalePrice']>upper),'SalePrice'] = np.nan
data['SalePrice'] = data['SalePrice'].fillna(data['SalePrice'].mean()).astype(float).round(0)

data['SalePrice'] = pd.to_numeric(data['SalePrice'],downcast='integer')


#03:
data['MSSubClass'] = pd.to_numeric(data['MSSubClass'],errors='coerce')

Q1 = data['MSSubClass'].quantile(0.25)
Q3 = data['MSSubClass'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['MSSubClass']<lower) | (data['MSSubClass']>upper),'MSSubClass'] = np.nan
data['MSSubClass'] = data['MSSubClass'].fillna(data['MSSubClass'].mean()).astype(float).round(0)


data['MSSubClass'] = pd.to_numeric(data['MSSubClass'],downcast='integer')


#04:
# print(data['MSZoning'].value_counts())
data['MSZoning'] = data['MSZoning'].replace(['NULL','ERROR','N/A','UNKNOWN'],np.nan)
data['MSZoning'] = data['MSZoning'].fillna('RH').astype('object')
data['MSZoning'] = data['MSZoning'].astype('object')
# Q1 = data['MSZoning'].quantile(0.25)
# Q3 = data['MSZoning'].quantile(0.75)
# IQR = Q3-Q1
# lower = Q1-1.5*IQR
# upper = Q3+1.5*IQR
# data.loc[(data['MSZoning']<lower) | (data['MSZoning']>upper),'MSZoning'] = np.nan
# data['MSZoning'] = data['MSZoning'].fillna(data['MSZoning'].mean()).astype(float).round(0)


#05:
data['LotFrontage'] = pd.to_numeric(data['LotFrontage'],errors='coerce')
data['LotFrontage'] = data['LotFrontage'].fillna(data['LotFrontage'].mean()).astype(float).round(0)

Q1 = data['LotFrontage'].quantile(0.25)
Q3 = data['LotFrontage'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['LotFrontage']<lower) | (data['LotFrontage']>upper),'LotFrontage'] = np.nan
data['LotFrontage'] = data['LotFrontage'].fillna(data['LotFrontage'].mean()).astype(float).round(0)

data['LotFrontage'] = pd.to_numeric(data['LotFrontage'],downcast='integer')


#06:
data['LotArea'] = pd.to_numeric(data['LotArea'],errors='coerce')

Q1 = data['LotArea'].quantile(0.25)
Q3 = data['LotArea'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['LotArea']<lower) | (data['LotArea']>upper),'LotArea'] = np.nan
data['LotArea'] = data['LotArea'].fillna(data['LotArea'].mean()).astype(float).round(0)

data['LotArea'] = pd.to_numeric(data['LotArea'],downcast='integer')


#07:
data['Street'] = data['Street'].replace(['NULL','N/A','UNKNOWN','ERROR'],np.nan)
data['Street'] = data['Street'].astype('object')
#08:
# print(data['Alley'].value_counts())
data['Alley'] = data['Alley'].replace(['NULL','N/A','ERROR','UNKNOWN'],np.nan)
col = ['Pave','Grvl']
a = data[data['Alley'].isna()].index
b = np.random.choice(col,size=len(a))
data.loc[a,'Alley'] = b
data['Alley'] = data['Alley'].astype('object')

#09:
# print(data['LotShape'].value_counts())
data['LotShape'] = data['LotShape'].replace(['NULL','N/A','ERROR','UNKNOWN'],np.nan)
cols = ['IR2','IR3']
aa = data[data['LotShape'].isna()].index
bb = np.random.choice(cols,size=len(aa))
data.loc[aa,'LotShape'] = bb
data['LotShape'] = data['LotShape'].astype('object')

#10:
data['LandContour'] = data['LandContour'].replace(['NULL','N/A','UNKNOWN','ERROR'],np.nan)
data['LandContour'] = data['LandContour'].astype('object')

#11:
data['Utilities'] = data['Utilities'].replace(['NULL','N/A','UNKNOWN','ERROR'],np.nan)
data['Utilities'] = data['Utilities'].fillna('AllPub').astype(object)
data['Utilities'] = data['Utilities'].astype('object')

#12:
# print(data['LotConfig'].value_counts())
data['LotConfig'] = data['LotConfig'].replace(['N/A','ERROR','NULL','UNKNOWN'],np.nan)
# print(data['LotConfig'].isnull().sum())
data['LotConfig'] = data['LotConfig'].astype('object')

#13:
data['LandSlope'] = data['LandSlope'].replace(['N/A','ERROR','UNKNOWN','NULL'],np.nan)
data['LandSlope'] = data['LandSlope'].astype('object')

#14:
# print(data['Neighborhood'].value_counts())
data['Neighborhood'] = data['Neighborhood'].replace(['N/A','ERROR','NULL','UNKNOWN'],np.nan)
data['Neighborhood'] = data['Neighborhood'].astype('object')

#15:
data['Condition1'] = data['Condition1'].replace(['N/A','ERROR','NULL','UNKNOWN'],np.nan)
data['Condition1'] = data['Condition1'].astype('object')

#16:
data['Condition2'] = data['Condition2'].replace(['N/A','ERROR','NULL','UNKNOWN'],np.nan)
data['Condition2'] = data['Condition2'].astype('object')

#17:
data['BldgType'] = data['BldgType'].replace(['N/A','ERROR','NULL','UNKNOWN'],np.nan)
data['BldgType'] = data['BldgType'].astype('object')

#18:
data['HouseStyle'] = data['HouseStyle'].replace(['N/A','ERROR','NULL','UNKNOWN'],np.nan)
data['HouseStyle'] = data['HouseStyle'].astype('object')

#19:
data['OverallQual'] = pd.to_numeric(data['OverallQual'],errors='coerce')

Q1 = data['OverallQual'].quantile(0.25)
Q3 = data['OverallQual'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['OverallQual']<lower) | (data['OverallQual']>upper),'OverallQual'] = np.nan
data['OverallQual'] = data['OverallQual'].fillna(data['OverallQual'].mean()).astype(float).round(0)

data['OverallQual'] = pd.to_numeric(data['OverallQual'],downcast='integer')


#20:
data['OverallCond'] = pd.to_numeric(data['OverallCond'],errors='coerce')

Q1 = data['OverallCond'].quantile(0.25)
Q3 = data['OverallCond'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['OverallCond']<lower) | (data['OverallCond']>upper),'OverallCond'] = np.nan
data['OverallCond'] = data['OverallCond'].fillna(data['OverallCond'].mean()).astype(float).round(0)

data['OverallCond'] = pd.to_numeric(data['OverallCond'],downcast='integer')


#21:
data['YearBuilt'] = pd.to_numeric(data['YearBuilt'],errors='coerce')

Q1 = data['YearBuilt'].quantile(0.25)
Q3 = data['YearBuilt'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['YearBuilt']<lower) | (data['YearBuilt']>upper),'YearBuilt'] = np.nan
data['YearBuilt'] = data['YearBuilt'].fillna(data['YearBuilt'].mean()).astype(float).round(0)

data['YearBuilt'] = pd.to_numeric(data['YearBuilt'],downcast='integer')


#22:
data['YearRemodAdd'] = pd.to_numeric(data['YearRemodAdd'],errors='coerce')

Q1 = data['YearRemodAdd'].quantile(0.25)
Q3 = data['YearRemodAdd'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['YearRemodAdd']<lower) | (data['YearRemodAdd']>upper),'YearRemodAdd'] = np.nan
data['YearRemodAdd'] = data['YearRemodAdd'].fillna(data['YearRemodAdd'].mean()).astype(float).round(0)

data['YearRemodAdd'] = pd.to_numeric(data['YearRemodAdd'],downcast='integer')


#23:
data['RoofStyle'] = data['RoofStyle'].replace(['N/A','ERROR','NULL','UNKNOWN'],np.nan)
data['RoofStyle'] = data['RoofStyle'].astype('object')

#24:
data['RoofMatl'] = data['RoofMatl'].replace(['N/A','ERROR','NULL','UNKNOWN'],np.nan)
data['RoofMatl'] = data['RoofMatl'].astype('object')

#25:
data['Exterior1st'] = data['Exterior1st'].replace(['N/A','ERROR','NULL','UNKNOWN'],np.nan)
data['Exterior1st'] = data['Exterior1st'].fillna('AspShn').astype('object')
data['Exterior1st'] = data['Exterior1st'].astype('object')

#26:
# print(data['Exterior2nd'].value_counts())
data['Exterior2nd'] = data['Exterior2nd'].fillna('AsphShn').astype('object')

#27:
# print(data['MasVnrType'].value_counts())
data['MasVnrType'] = data['MasVnrType'].replace(['N/A','ERROR','NULL','UNKNOWN'],np.nan)
colss = ['Stone','BrkCmn']
aaa = data[data['MasVnrType'].isna()].index
bbb = np.random.choice(colss,size=len(aaa))
data.loc[aaa,'MasVnrType']=bbb
data['MasVnrType'] = data['MasVnrType'].astype('object')

#28:
data['MasVnrArea'] = pd.to_numeric(data['MasVnrArea'],errors='coerce')
data['MasVnrArea'] = data['MasVnrArea'].bfill().astype(float).round(1)

Q1 = data['MasVnrArea'].quantile(0.25)
Q3 = data['MasVnrArea'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['MasVnrArea']<lower) | (data['MasVnrArea']>upper),'MasVnrArea'] = np.nan
data['MasVnrArea'] = data['MasVnrArea'].fillna(data['MasVnrArea'].mean()).astype(float).round(0)

data['MasVnrArea'] = pd.to_numeric(data['MasVnrArea'],downcast='integer')


#29:
data['ExterQual'] = data['ExterQual'].replace(['N/A','ERROR','NULL','UNKNOWN'],np.nan)
data['ExterQual'] = data['ExterQual'].astype('object')

#30:
data['ExterCond'] = data['ExterCond'].replace(['N/A','NULL','UNKNOWN','ERROR'],np.nan)
data['ExterCond'] = data['ExterCond'].astype('object')

#31:
data['Foundation'] = data['Foundation'].replace(['N/A','NULL','ERROR','UNKNOWN'],np.nan)
data['Foundation'] = data['Foundation'].astype('object')

#32:
data['BsmtQual'] = data['BsmtQual'].replace(['N/A','NULL','UNKNOWN','ERROR'],np.nan)
data['BsmtQual'] = data['BsmtQual'].fillna('Fa').astype(object)
data['BsmtQual'] = data['BsmtQual'].astype('object')

#33:
data['BsmtCond'] = data['BsmtCond'].replace(['N/A','ERROR','UNKNOWN','NULL'],np.nan)
data['BsmtCond'] = data['BsmtCond'].fillna('Po').astype('object')
data['BsmtCond'] = data['BsmtCond'].astype('object')

#34:
data['BsmtExposure'] = data['BsmtExposure'].replace(['NULL','N/A','UNKNOWN','ERROR'],np.nan)
col4 = ['Gd','Mn']
a4 = data[data['BsmtExposure'].isna()].index
b4 = np.random.choice(col4,size=len(a4))
data.loc[a4,'BsmtExposure'] = b4
data['BsmtExposure'] = data['BsmtExposure'].astype('object')

#35:
data['BsmtFinType1'] = data['BsmtFinType1'].replace(['N/A','NULL','UNKNOWN','ERROR'],np.nan)
data['BsmtFinType1'] = data['BsmtFinType1'].fillna('LwQ').astype('object')
# print(data['BsmtFinType1'].isnull().sum())
data['BsmtFinType1'] = data['BsmtFinType1'].astype('object')

#36:
data['BsmtFinSF1'] = pd.to_numeric(data['BsmtFinSF1'],errors='coerce')
data['BsmtFinSF1'] = data['BsmtFinSF1'].ffill().astype(int)

Q1 = data['BsmtFinSF1'].quantile(0.25)
Q3 = data['BsmtFinSF1'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['BsmtFinSF1']<lower) | (data['BsmtFinSF1']>upper),'BsmtFinSF1'] = np.nan
data['BsmtFinSF1'] = data['BsmtFinSF1'].fillna(data['BsmtFinSF1'].mean()).astype(float).round(0)
data['BsmtFinSF1'] = pd.to_numeric(data['BsmtFinSF1'],downcast='integer')


#366
data['BsmtFinSF2'] = pd.to_numeric(data['BsmtFinSF2'],errors='coerce')
data['BsmtFinSF2'] = data['BsmtFinSF2'].ffill().astype(int)

Q1 = data['BsmtFinSF2'].quantile(0.25)
Q3 = data['BsmtFinSF2'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['BsmtFinSF2']<lower) | (data['BsmtFinSF2']>upper),'BsmtFinSF2'] = np.nan
data['BsmtFinSF2'] = data['BsmtFinSF2'].fillna(data['BsmtFinSF2'].mean()).astype(float).round(0)
data['BsmtFinSF2'] = pd.to_numeric(data['BsmtFinSF2'],downcast='integer')



#37:
data['LowQualFinSF'] = pd.to_numeric(data['LowQualFinSF'],errors='coerce')
Q1 = data['LowQualFinSF'].quantile(0.25)
Q3 = data['LowQualFinSF'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['LowQualFinSF']<lower) | (data['LowQualFinSF']>upper),'LowQualFinSF'] = np.nan
data['LowQualFinSF'] = data['LowQualFinSF'].fillna(data['LowQualFinSF'].mean()).astype(float).round(0)

data['LowQualFinSF'] = pd.to_numeric(data['LowQualFinSF'],downcast='integer')


#38:
data['GrLivArea'] = data['GrLivArea'].replace(['N/A','NULL','UNKNOWN','ERROR'],np.nan)
Q1 = data['GrLivArea'].quantile(0.25)
Q3 = data['GrLivArea'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['GrLivArea']<lower) | (data['GrLivArea']>upper),'GrLivArea'] = np.nan
data['GrLivArea'] = data['GrLivArea'].fillna(data['GrLivArea'].mean()).astype(float).round(0)
data['GrLivArea'] = data['GrLivArea'].astype('object')


#39:
data['BsmtFullBath'] = pd.to_numeric(data['BsmtFullBath'],errors='coerce')
data['BsmtFullBath'] = data['BsmtFullBath'].fillna(3).astype(float).round(0)

Q1 = data['BsmtFullBath'].quantile(0.25)
Q3 = data['BsmtFullBath'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['BsmtFullBath']<lower) | (data['BsmtFullBath']>upper),'BsmtFullBath'] = np.nan
data['BsmtFullBath'] = data['BsmtFullBath'].fillna(data['BsmtFullBath'].mean()).astype(float).round(0)


data['BsmtFullBath'] = pd.to_numeric(data['BsmtFullBath'],downcast='integer')


#399
data['BsmtHalfBath'] = pd.to_numeric(data['BsmtHalfBath'],errors='coerce')
data['BsmtHalfBath'] = data['BsmtHalfBath'].fillna(3).astype(float).round(0)

Q1 = data['BsmtHalfBath'].quantile(0.25)
Q3 = data['BsmtHalfBath'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['BsmtHalfBath']<lower) | (data['BsmtHalfBath']>upper),'BsmtHalfBath'] = np.nan
data['BsmtHalfBath'] = data['BsmtHalfBath'].fillna(data['BsmtHalfBath'].mean()).astype(float).round(0)


data['BsmtHalfBath'] = pd.to_numeric(data['BsmtHalfBath'],downcast='integer')


#40:
data['FullBath'] = pd.to_numeric(data['FullBath'],errors='coerce')

Q1 = data['FullBath'].quantile(0.25)
Q3 = data['FullBath'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['FullBath']<lower) | (data['FullBath']>upper),'FullBath'] = np.nan
data['FullBath'] = data['FullBath'].fillna(data['FullBath'].mean()).astype(float).round(0)

data['FullBath'] = pd.to_numeric(data['FullBath'],downcast='integer')


#41:
data['HalfBath'] = pd.to_numeric(data['HalfBath'],errors='coerce')

Q1 = data['HalfBath'].quantile(0.25)
Q3 = data['HalfBath'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['HalfBath']<lower) | (data['HalfBath']>upper),'HalfBath'] = np.nan
data['HalfBath'] = data['HalfBath'].fillna(data['HalfBath'].mean()).astype(float).round(0)

data['HalfBath'] = pd.to_numeric(data['HalfBath'],downcast='integer')


#42:
data['BedroomAbvGr'] = pd.to_numeric(data['BedroomAbvGr'],errors='coerce')

Q1 = data['BedroomAbvGr'].quantile(0.25)
Q3 = data['BedroomAbvGr'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['BedroomAbvGr']<lower) | (data['BedroomAbvGr']>upper),'BedroomAbvGr'] = np.nan
data['BedroomAbvGr'] = data['BedroomAbvGr'].fillna(data['BedroomAbvGr'].mean()).astype(float).round(0)

data['BedroomAbvGr'] = pd.to_numeric(data['BedroomAbvGr'],downcast='integer')


#43
data['KitchenAbvGr'] = pd.to_numeric(data['KitchenAbvGr'],errors='coerce')

Q1 = data['KitchenAbvGr'].quantile(0.25)
Q3 = data['KitchenAbvGr'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['KitchenAbvGr']<lower) | (data['KitchenAbvGr']>upper),'KitchenAbvGr'] = np.nan
data['KitchenAbvGr'] = data['KitchenAbvGr'].fillna(data['KitchenAbvGr'].mean()).astype(float).round(0)

data['KitchenAbvGr'] = pd.to_numeric(data['KitchenAbvGr'],downcast='integer')


#44:
data['KitchenQual'] = data['KitchenQual'].replace(['N/A','ERROR','UNKNOWN','NULL'],np.nan)
data['KitchenQual'] = data['KitchenQual'].bfill().astype('object')
data['KitchenQual'] = data['KitchenQual'].astype('object')

#45:
data['TotRmsAbvGrd'] = data['TotRmsAbvGrd'].replace(['N/A','ERROR','UKNOWN','NULL'],np.nan)
data['TotRmsAbvGrd'] = data['TotRmsAbvGrd'].astype('object')

#46:
data['Functional'] = data['Functional'].replace(['N/A','UNKNOWN','NULL','ERROR'],np.nan)
data['Functional'] = data['Functional'].fillna('Sev').astype('object')
data['Functional'] = data['Functional'].astype('object')

#47:
data['Fireplaces'] = pd.to_numeric(data['Fireplaces'],errors='coerce')

Q1 = data['Fireplaces'].quantile(0.25)
Q3 = data['Fireplaces'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['Fireplaces']<lower) | (data['Fireplaces']>upper),'Fireplaces'] = np.nan
data['Fireplaces'] = data['Fireplaces'].fillna(data['Fireplaces'].mean()).astype(float).round(0)

data['Fireplaces'] = pd.to_numeric(data['Fireplaces'],downcast='integer')


#48:
data['FireplaceQu'] = data['FireplaceQu'].replace(['N/A','ERROR','UNKNOWN','NULL'],np.nan)
col5 = ['Fa','Po','Ex']
a5 = data[data['FireplaceQu'].isna()].index
b5 = np.random.choice(col5,size=len(a5))
data.loc[a5,'FireplaceQu'] = b5
data['FireplaceQu'] = data['FireplaceQu'].astype('object')

#49:
data['GarageType'] = data['GarageType'].replace(['N/A','ERROR','UNKNOWN','NULL'],np.nan)
col6 = ['CarPort','2Types','Basment']
a6 = data[data['GarageType'].isna()].index
b6 = np.random.choice(col6,size=len(a6))
data.loc[a6,'GarageType'] = b6
data['GarageType'] = data['GarageType'].astype('object')

#50:
data['GarageYrBlt'] = pd.to_numeric(data['GarageYrBlt'],errors='coerce')
data['GarageYrBlt'] = data['GarageYrBlt'].fillna(data['GarageYrBlt'].mean()).astype(float).round(0)

Q1 = data['GarageYrBlt'].quantile(0.25)
Q3 = data['GarageYrBlt'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['GarageYrBlt']<lower) | (data['GarageYrBlt']>upper),'GarageYrBlt'] = np.nan
data['GarageYrBlt'] = data['GarageYrBlt'].fillna(data['GarageYrBlt'].mean()).astype(float).round(0)

data['GarageYrBlt'] = pd.to_numeric(data['GarageYrBlt'],downcast='integer')


#51:
data['GarageFinish'] = data['GarageFinish'].replace(['N/A','NULL','ERROR','UNKNOWN'],np.nan)
col7 = ['RFn','Fin']
a7 = data[data['GarageFinish'].isna()].index
b7 = np.random.choice(col7,size=len(a7))
data.loc[a7,'GarageFinish'] = b7
data['GarageFinish'] = data['GarageFinish'].astype('object')

#52:
data['GarageCars'] = pd.to_numeric(data['GarageCars'],errors='coerce')
data['GarageCars'] = data['GarageCars'].fillna(5).astype(float).round(0)

Q1 = data['GarageCars'].quantile(0.25)
Q3 = data['GarageCars'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['GarageCars']<lower) | (data['GarageCars']>upper),'GarageCars'] = np.nan
data['GarageCars'] = data['GarageCars'].fillna(data['GarageCars'].mean()).astype(float).round(0)

data['GarageCars'] = pd.to_numeric(data['GarageCars'],downcast='integer')


#53:
data['GarageArea'] = pd.to_numeric(data['GarageArea'],errors='coerce')
data['GarageArea'] = data['GarageArea'].fillna(1).astype(float).round(0)

Q1 = data['GarageArea'].quantile(0.25)
Q3 = data['GarageArea'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['GarageArea']<lower) | (data['GarageArea']>upper),'GarageArea'] = np.nan
data['GarageArea'] = data['GarageArea'].fillna(data['GarageArea'].mean()).astype(float).round(0)

data['GarageArea'] = pd.to_numeric(data['GarageArea'],downcast='integer')


#54:
data['GarageQual'] = data['GarageQual'].replace(['N/A','NULL','UNKNOWN','NULL'],np.nan)
col8 = ['Po','Gd','Fa']
a8 = data[data['GarageQual'].isna()].index
b8 = np.random.choice(col8,size=len(a8))
data.loc[a8,'GarageQual'] = b8
data['GarageQual'] = data['GarageQual'].astype('object')

#55:
data['GarageCond'] = data['GarageCond'].replace(['N/A','NULL','UNKNOWN','ERROR'],np.nan)
col9 = ['Ex','Gd','Po','Fa']
a9 = data[data['GarageCond'].isna()].index
b9 = np.random.choice(col9,size=len(a9))
data.loc[a9,'GarageCond'] = b9
data['GarageCond']=data['GarageCond'].astype('object')

#56:
data['PavedDrive'] = data['PavedDrive'].replace(['N/A','NULL','ERROR','UNKNOWN'],np.nan)
data['PavedDrive'] = data['PavedDrive'].astype('object')

#57:
data['WoodDeckSF'] = pd.to_numeric(data['WoodDeckSF'],errors='coerce')

Q1 = data['WoodDeckSF'].quantile(0.25)
Q3 = data['WoodDeckSF'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['WoodDeckSF']<lower) | (data['WoodDeckSF']>upper),'WoodDeckSF'] = np.nan
data['WoodDeckSF'] = data['WoodDeckSF'].fillna(data['WoodDeckSF'].mean()).astype(float).round(0)

data['WoodDeckSF'] = pd.to_numeric(data['WoodDeckSF'],downcast='integer')


#58:
data['OpenPorchSF'] = pd.to_numeric(data['OpenPorchSF'],errors='coerce')

Q1 = data['OpenPorchSF'].quantile(0.25)
Q3 = data['OpenPorchSF'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['OpenPorchSF']<lower) | (data['OpenPorchSF']>upper),'OpenPorchSF'] = np.nan
data['OpenPorchSF'] = data['OpenPorchSF'].fillna(data['OpenPorchSF'].mean()).astype(float).round(0)

data['OpenPorchSF'] = pd.to_numeric(data['OpenPorchSF'],downcast='integer')


#59:
data['EnclosedPorch'] = pd.to_numeric(data['EnclosedPorch'],errors='coerce')

Q1 = data['EnclosedPorch'].quantile(0.25)
Q3 = data['EnclosedPorch'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['EnclosedPorch']<lower) | (data['EnclosedPorch']>upper),'EnclosedPorch'] = np.nan
data['EnclosedPorch'] = data['EnclosedPorch'].fillna(data['EnclosedPorch'].mean()).astype(float).round(0)

data['EnclosedPorch'] = pd.to_numeric(data['EnclosedPorch'],downcast='integer')


#60:
data['3SsnPorch'] = pd.to_numeric(data['3SsnPorch'],errors='coerce')

Q1 = data['3SsnPorch'].quantile(0.25)
Q3 = data['3SsnPorch'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['3SsnPorch']<lower) | (data['3SsnPorch']>upper),'3SsnPorch'] = np.nan
data['3SsnPorch'] = data['3SsnPorch'].fillna(data['3SsnPorch'].mean()).astype(float).round(0)

data['3SsnPorch'] = pd.to_numeric(data['3SsnPorch'],downcast='integer')


#61:
data['ScreenPorch'] = pd.to_numeric(data['ScreenPorch'],errors='coerce')

Q1 = data['ScreenPorch'].quantile(0.25)
Q3 = data['ScreenPorch'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['ScreenPorch']<lower) | (data['ScreenPorch']>upper),'ScreenPorch'] = np.nan
data['ScreenPorch'] = data['ScreenPorch'].fillna(data['ScreenPorch'].mean()).astype(float).round(0)

data['ScreenPorch'] = pd.to_numeric(data['ScreenPorch'],downcast='integer')


#62:
data['PoolArea'] = pd.to_numeric(data['PoolArea'],errors='coerce')

Q1 = data['PoolArea'].quantile(0.25)
Q3 = data['PoolArea'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['PoolArea']<lower) | (data['PoolArea']>upper),'PoolArea'] = np.nan
data['PoolArea'] = data['PoolArea'].fillna(data['PoolArea'].mean()).astype(float).round(0)



#63:
data['PoolQC'] = data['PoolQC'].replace(['N/A','NULL','ERROR','UNKNOWN'],np.nan)
col10 = ['Ex','Gd']
a10 = data[data['PoolQC'].isna()].index
b10 = np.random.choice(col10,size=len(a10))
data.loc[a10,'PoolQC'] = b10
data['PoolQC'] = data['PoolQC'].astype('object')

#64:
# Fence', 'MiscFeature', 'MiscVal', 'MoSold', 'YrSold', 'SaleType'
data['Fence'] = data['Fence'].replace(['N/A','ERROR','NULL','UNKNOWN'],np.nan)
col11 = ['MnPrv','GdPrv','GdWo','MnWw']
a11 = data[data['Fence'].isna()].index
b11 = np.random.choice(col11,size=len(a11))
data.loc[a11,'Fence'] = b11
data['Fence'] = data['Fence'].astype('object')

#65:
data['MiscFeature'] = data['MiscFeature'].replace(['N/A','NULL','ERROR','UNKNOWN'],np.nan)
col12 = ['Shed','Gar2','Othr']

a12 = data[data['MiscFeature'].isna()].index
b12 = np.random.choice(col12,size=len(a12))
data.loc[a12,'MiscFeature'] = b12
data['MiscFeature'] = data['MiscFeature'].astype('object')

#66:
data['MiscVal'] = pd.to_numeric(data['MiscVal'],errors='coerce')

Q1 = data['MiscVal'].quantile(0.25)
Q3 = data['MiscVal'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['MiscVal']<lower) | (data['MiscVal']>upper),'MiscVal'] = np.nan
data['MiscVal'] = data['MiscVal'].fillna(data['MiscVal'].mean()).astype(float).round(0)



#67:
data['MoSold'] = pd.to_numeric(data['MoSold'],errors='coerce')

Q1 = data['MoSold'].quantile(0.25)
Q3 = data['MoSold'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['MoSold']<lower) | (data['MoSold']>upper),'MoSold'] = np.nan
data['MoSold'] = data['MoSold'].fillna(data['MoSold'].mean()).astype(float).round(0)



#68:
data['YrSold'] = pd.to_numeric(data['YrSold'],errors='coerce')

Q1 = data['YrSold'].quantile(0.25)
Q3 = data['YrSold'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['YrSold']<lower) | (data['YrSold']>upper),'YrSold'] = np.nan
data['YrSold'] = data['YrSold'].fillna(data['YrSold'].mean()).astype(float).round(0)



#69:
data['SaleType'] = data['SaleType'].replace(['N/A','NULL','ERROR','UNKNOWN'],np.nan)
data['SaleType'] = data['SaleType'].bfill().astype('object')
data['SaleType'] = data['SaleType'].astype('object')

#70:
data['SaleCondition'] = data['SaleCondition'].replace(['N/A','ERROR','NULL','UNKNOWN'],np.nan)
data['SaleCondition'] = data['SaleCondition'].astype('object')

data = data.drop_duplicates(keep='first')

#
data['BsmtFinType2'] = data['BsmtFinType2'].replace(['N/A','NULL','ERROR','UNKNOWN'],np.nan)

col12 = ['Rec','LwQ','BLQ','ALQ','GLQ']
a12 = data[data['BsmtFinType2'].isna()].index
b12 = np.random.choice(col12,size=len(a12))
data.loc[a12,'BsmtFinType2'] = b12
data['BsmtFinType2'] = data['BsmtFinType2'].astype('object')

#
data['BsmtUnfSF'] = pd.to_numeric(data['BsmtUnfSF'],errors='coerce')
data['BsmtUnfSF'] = data['BsmtUnfSF'].ffill().astype(int)

Q1 = data['BsmtUnfSF'].quantile(0.25)
Q3 = data['BsmtUnfSF'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['BsmtUnfSF']<lower) | (data['BsmtUnfSF']>upper),'BsmtUnfSF'] = np.nan
data['BsmtUnfSF'] = data['BsmtUnfSF'].fillna(data['BsmtUnfSF'].mean()).astype(float).round(0)
data['BsmtUnfSF'] = pd.to_numeric(data['BsmtUnfSF'],downcast='integer')

#
data['TotalBsmtSF'] = pd.to_numeric(data['TotalBsmtSF'],errors='coerce')
data['TotalBsmtSF'] = data['TotalBsmtSF'].ffill().astype(int)

Q1 = data['TotalBsmtSF'].quantile(0.25)
Q3 = data['TotalBsmtSF'].quantile(0.75)
IQR = Q3-Q1
lower = Q1-1.5*IQR
upper = Q3+1.5*IQR
data.loc[(data['TotalBsmtSF']<lower) | (data['TotalBsmtSF']>upper),'TotalBsmtSF'] = np.nan
data['TotalBsmtSF'] = data['TotalBsmtSF'].fillna(data['TotalBsmtSF'].mean()).astype(float).round(0)
data['TotalBsmtSF'] = pd.to_numeric(data['TotalBsmtSF'],downcast='integer')



data.reset_index(drop=True,inplace=True)

obj_cols = data.select_dtypes(include='object').columns.tolist()
num_cols = data.select_dtypes(include=[np.number]).columns.tolist()

# --- Numeric columns: convert, round, fill median ---
for col in num_cols:
    data[col] = pd.to_numeric(data[col], errors='coerce').astype(float).round(0)
    data[col] = data[col].fillna(data[col].median())

# --- Object columns: ensure object type + fill missing ---
# for col in obj_cols:
#     data[col] = data[col].replace(['N/A','NULL','ERROR','UNKNOWN'],np.nan)

# --- Encode categorical (pandas way, like LabelEncoder) ---
for col in obj_cols:
    data[col] = data[col].astype('category').cat.codes               #VIPPP

# --- Scale numeric columns (pandas math way) ---
# for col in num_cols:
#     data[col] = (data[col] - data[col].mean()) / data[col].std()



obj = data.select_dtypes(include='object').columns
a = pd.get_dummies(obj,drop_first=True,dtype=int)

num = data.select_dtypes(include='number')
b = (num-num.mean())/num.std()




df = pd.concat([a,b],axis=1)
print(df)
df['Utilities'] = df['Utilities'].fillna(1).astype(int)
df['BsmtFinSF2'] = df['BsmtFinSF2'].fillna(0).astype(int)
df['LowQualFinSF'] = df['LowQualFinSF'].fillna(1).astype(int)
# data['LowQualFinSF'] = data['LowQualFinSF'].fillna(2).astype(int)
df['BsmtHalfBath'] = df['BsmtHalfBath'].fillna(3).astype(int)
df['MiscVal'] = df['MiscVal'].fillna(4).astype(int)
df['PoolArea'] = df['PoolArea'].fillna(0).astype(int)
df['ScreenPorch'] = df['ScreenPorch'].fillna(4).astype(int)
df['3SsnPorch'] = df['3SsnPorch'].fillna(6).astype(int)
df['EnclosedPorch'] = df['EnclosedPorch'].fillna(7).astype(int)
df['KitchenAbvGr'] = df['KitchenAbvGr'].fillna(1).astype(int)


# print(df.isnull().sum().tail(30))
print(df)
df.to_csv(r"D:\4444.csv",index=False)
















import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv(r"D:\PP_Project_4.csv",encoding='latin1',low_memory=False)

sns.set_context('talk')
sns.set_palette('coolwarm')
sns.set_style('white')

sns.histplot(data['Id'],kde=True,color='red',bins='auto')
plt.title('Id')
plt.xlabel('value')
plt.ylabel('Frequency')
plt.show()

sns.boxplot(data=data['Id'],color='red')
plt.title('Id')
plt.xlabel('value')
plt.ylabel('Frequency')
plt.show()

sns.violinplot(data=data['Id'],color='red')
plt.title('Id')
plt.xlabel('value')
plt.ylabel('Frequency')
plt.show()

sns.scatterplot(x=data['Id'],y=data['MoSold'],s=100,color='red')
plt.title('Id')
plt.xlabel('value')
plt.ylabel('Frequency')
plt.show()

a = data.corr(numeric_only=True)
sns.heatmap(a,cmap=True,fmt='.2f')
plt.title('Id')
plt.xlabel('value')
plt.ylabel('Frequency')
plt.show() 



import pandas as pd
import numpy as np

data = pd.read_csv(r"D:\ML.csv",encoding='latin1')
pd.set_option('future.no_silent_downcasting',True)

# print(data.columns)  #'CustomerID', 'Age', 'Gender', 'City', 'Salary', 'Purchased'

# print(data['CustomerID'].isnull().sum())
# print(data['Age'].min())
data['Age'] = data['Age'].fillna(data['Age'].mean()).astype(int)

data['Gender'] = data['Gender'].ffill().astype('category')

cols =['Grw','Sialkot']
a = data[data['City'].isna()].index
b = np.random.choice(cols,size=len(a))
data.loc[a,'City'] = b
data['City'] = data['City'].astype('category')

data['Salary'] = data['Salary'].fillna(data['Salary'].mean()).astype(int)

# print(data['Purchased'])
data['Purchased'] = data['Purchased'].ffill().astype('category')

data = data.drop_duplicates(keep='first')

cols = ['Age','Salary','CustomerID']
for col in cols:
    Q1 = data[col].quantile(0.25)
    Q3 = data[col].quantile(0.75)
    IQR=Q3-Q1
    lower = Q1-1.5*IQR
    upper = Q3+1.5*IQR
    # data.loc[(data[col]<lower) | (data[col]>upper),col] = np.nan
    data[col].fillna(data[col].mean()).astype(int).round(0)
# data = data.copy()
'''


# # for col in cat:   jb ak operation multiple columns pr apply krna ho to.

# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import LabelEncoder,OneHotEncoder

# data = pd.read_csv(r"D:\MLL.csv",encoding='latin1',low_memory=False)

# X = data.drop('Age',axis=1)
# y = data['City']
# X_train,X_test,y_train,y_test = train_test_split(
#     X,y,train_size=0.8,test_size=0.2,random_state=42,shuffle=False
# )
# # print(f"Train: {X_train.shape,X_test.shape}")
# # print(f"Test: {y_train.shape,y_test.shape}")

# data['Gender'] = data['Gender'].astype('category')
# data['Purchased'] = data['Purchased'].astype('category')
# data['City'] = data['City'].astype('object')

# # le = LabelEncoder()
# # cat = data.select_dtypes(include=['category']).columns
# # for col in cat:
# #     data[col] = le.fit_transform(data[col])
# # print(data)

# # obj = data.select_dtypes(include=['object']).columns
# # ohe = OneHotEncoder(sparse_output=False,handle_unknown='ignore')
# # encoded = ohe.fit_transform(data[obj])
# # a = pd.DataFrame(encoded,columns=ohe.get_feature_names_out(obj))
# # # data = data.drop(obj,axis=1)
# # con = pd.concat([encoded,a],axis=1)
# # print(con)

# obj = data.select_dtypes(include=['object']).columns
# ohe = OneHotEncoder(sparse_output=False,handle_unknown='ignore')
# encoded = ohe.fit_transform(data[obj])
# a = pd.DataFrame(encoded,columns=ohe.get_feature_names_out(obj))
# data = data.drop(obj,axis=1)
# con = pd.concat([data,a],axis=1)
# print(con)



'''
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.linear_model import LinearRegression

# Step 1: Read dataset
data = pd.read_csv(r"D:\MMLL.csv", encoding='latin1', low_memory=False)

# Step 2: Select features
X = data[['Age']]
y = data[['Salary']]  # 👈 very important: double bracket for 2D shape

# Step 3: Initialize scalers
scaler_X = MinMaxScaler()
scaler_y = MinMaxScaler()

# Step 4: Fit & transform both
X_scaled = scaler_X.fit_transform(X)
y_scaled = scaler_y.fit_transform(y)

# Step 5: Train model on scaled data
model = LinearRegression()
model.fit(X_scaled, y_scaled)

# Step 6: Predict for a new input
new_value = [[60]]
new_value_scaled = scaler_X.transform(new_value)
pred_scaled = model.predict(new_value_scaled)

# Step 7: Convert back to original salary
pred_original = scaler_y.inverse_transform(pred_scaled)

print("Predicted Salary (Original):", round(pred_original[0][0], 2))



import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder,OneHotEncoder
from sklearn.preprocessing import MinMaxScaler,StandardScaler,MaxAbsScaler
from sklearn.linear_model import LinearRegression
from sklearn.linear_model import Lasso,Ridge,ElasticNet

data = pd.read_csv(r"D:\MLL.csv",encoding='latin1',low_memory=False)

data[['CustomerID','Salary','Age']] = data[['CustomerID','Salary','Age']].astype(int)
data[['Gender','Purchased']] = data[['Gender','Purchased']].astype('category')
data['City'] = data['City'].astype('object')

le = LabelEncoder()
cat = data.select_dtypes(include=['category']).columns
for col in cat:
    data[col] = le.fit_transform(data[col])

obj = data.select_dtypes(include=['object']).columns
ohe = OneHotEncoder(sparse_output=False,handle_unknown='ignore')
encoded = ohe.fit_transform(data[obj])
a = pd.DataFrame(encoded,columns=ohe.get_feature_names_out(obj))
data = data.drop(obj,axis=1)
df = pd.concat([data,a],axis=1)

intt = df.select_dtypes(include=['int']).columns
scal = MinMaxScaler()
df[intt] = scal.fit_transform(df[intt])
# print(df)
# df.to_csv(r"D:\i.csv",index=False)

X = df[['Age','CustomerID','Purchased']]
y = df['Salary']
X_train,X_test,y_train,y_test = train_test_split(
    X,y,train_size=0.8,random_state=42,shuffle=False
)

# model = LinearRegression()
# X = df[['CustomerID','Purchased','City_Grw']]
# y = df['Age']
# model.fit(X,y)
# pred = model.predict([[4,0,1]])

# model1 = Ridge(alpha=1.0)
# model1.fit(X,y)
# pred = model1.predict([[20,2,0]])
# print(pred)

# model2 = Lasso(alpha=1.0)
# model2.fit(X,y)
# pred = model2.predict([[20,5,0]])

# model3 = ElasticNet(alpha=0.5,l1_ratio=0.5)
# model3.fit(X,y)
# pred = model3.predict([[20,5,0]])
# print(pred)



#Evaluation(check prediction that model perform outputs authentic or not)

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.linear_model import Ridge,Lasso,ElasticNet
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
import numpy as np

data = pd.read_csv(r"D:\MMLL.csv",encoding='latin1',low_memory=False)

X = data[['Age']]
y = data['Salary']
X_train,X_test,y_train,y_test = train_test_split(
    X,y,train_size=0.8,random_state=42,shuffle=True
)

model3 = ElasticNet(alpha=0.5,l1_ratio=0.5)
model3.fit(X_train,y_train)
pred = model3.predict([[30]])

y_pred = model3.predict(X_test)

r2 = r2_score(y_test,y_pred)
print(r2)


import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder,OneHotEncoder
from sklearn.preprocessing import MinMaxScaler,StandardScaler,MaxAbsScaler
from sklearn.linear_model import LinearRegression
from sklearn.linear_model import Ridge,Lasso,ElasticNet

data = pd.read_csv(r"D:\MLL.csv",encoding='latin1',low_memory=False)

data[['Gender','Purchased']] = data[['Gender','Purchased']].astype('category')
data['City'] = data['City'].astype('object')
data[['CustomerID','Age','Salary']] = data[['CustomerID','Age','Salary']].astype('int')

cat = data.select_dtypes(include=['category']).columns
le = LabelEncoder()
for col in cat:
    data[col] = le.fit_transform(data[col])

obj = data.select_dtypes(include=['object']).columns
ohe = OneHotEncoder(sparse_output=False,handle_unknown='ignore')
encoded = ohe.fit_transform(data[obj])
a = pd.DataFrame(encoded,columns=ohe.get_feature_names_out(obj))
data = data.drop(obj,axis=1)
df = pd.concat([data,a],axis=1)


intt = data.select_dtypes(include=['int']).columns
scal = MinMaxScaler()
df[intt] = scal.fit_transform(df[intt])

X = df[['CustomerID','Gender','Purchased','City_Grw']]
y = df['Salary']
X_train,X_test,y_train,y_test = train_test_split(
    X,y,train_size=0.8,random_state=42
)

model = Lasso(alpha=1.0)
model.fit(X,y)
pred = model.predict([[20,1,1,0]])
print(pred)

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor

data = pd.read_csv(r"D:\MMLL.csv",encoding='latin1',low_memory=False)

X = data[['Age','Gender','Purchased']]
y = data['Salary']
X_train,X_test,y_train,y_test = train_test_split(
    X,y,train_size=0.8,random_state=42,shuffle=False
)

model = PolynomialFeatures(degree=3)
xtr = model.fit_transform(X_train)
xts = model.transform(X_test)
model1 = LinearRegression()
model1.fit(xtr,y_train)
pred = model1.predict(xts)
print(pred)

model2 = DecisionTreeRegressor(max_depth=None,random_state=42)
model2.fit(X_train,y_train)
pred = model2.predict(X_test)
print(pred)

model3 = RandomForestRegressor(n_estimators=100,random_state=42)
model3.fit(X_train,y_train)
pred = model3.predict(X_test)
print(pred)'''







# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression,Lasso,Ridge,ElasticNet
# from sklearn.preprocessing import PolynomialFeatures
# from sklearn.ensemble import RandomForestRegressor
# from sklearn.tree import DecisionTreeRegressor

# data = pd.read_csv(r"D:\MMLL.csv",encoding='latin1',low_memory=False)

# X = data[['Age','Purchased','Gender']]
# y = data['Salary']
# X_train,X_test,y_train,y_test = train_test_split(
#     X,y,random_state=42,shuffle=False
# )

# model = LinearRegression()
# model.fit(X,y)
# pred = model.predict([[20,1,0]])
# print(pred)

# model1 = Ridge(alpha=1.0)
# model1.fit(X,y)
# pred = model1.predict([[20,1,0]])
# print(pred)

# model2 = Lasso(alpha=1.0)
# model2.fit(X,y)
# pred = model2.predict([[20,1,0]])
# print(pred)

# model3 = ElasticNet(alpha=0.5,random_state=42)
# model3.fit(X,y)
# pred = model3.predict([[20,1,0]])
# print(pred)

# model4 = RandomForestRegressor(n_estimators=100,random_state=42)
# model4.fit(X,y)
# pred = model4.predict([[20,1,0]])
# print(pred)

# model5 = DecisionTreeRegressor(max_depth=None,random_state=42)
# model5.fit(X,y)
# pred = model5.predict([[20,1,0]])
# print(pred)

# model6 = PolynomialFeatures(degree=3)
# xtr = model6.fit_transform(X_train)
# xts = model6.transform(X_test)
# modell6 = LinearRegression()
# modell6.fit(xtr,y_train)
# pred = modell6.predict(xts)
# print(pred)




# from sklearn.ensemble import RandomForestClassifier
# from sklearn.tree import DecisionTreeClassifier
# from sklearn.linear_model import LogisticRegression
# from sklearn.neighbors import KNeighborsClassifier
# from sklearn.svm import SVC

# X = data[['Salary','Purchased','Gender']]
# y = data['Age']
# X_train,X_test,y_train,y_test = train_test_split(
#     X,y,random_state=42,shuffle=False
# )  

# model = LogisticRegression(max_iter=1000)
# model.fit(X_train,y_train)
# pred = model.predict(X_test)
# print(pred)

# model2 = RandomForestClassifier(n_estimators=100)
# model2.fit(X_train,y_train)
# pred = model2.predict(X_test)
# print(pred)

# model3 = DecisionTreeClassifier(random_state=42)
# model3.fit(X_train,y_train)
# pred = model3.predict(X_test)
# print(pred)

# model4 = SVC(kernel='linear')
# model4.fit(X_train,y_train)
# pred = model4.predict(X_test)
# print(pred)

# model5 = KNeighborsClassifier(n_neighbors=5)
# model5.fit(X_train,y_train)
# pred = model5.predict(X_test)
# print(pred)



# plan_text = input("Enter text: ")
# key = int(input("Enter key: "))
# choose = input("Please select: \n"
#                "1.Encryption\n"
#                "2.Decryption")
# print(f"Your choice: {choose}")

# result = " "

# if choose==1:
#     for c in plan_text:
#         if c.isupper():
#             result = chr((ord(c)-65+key)%26+65)
#         elif c.isupper():
#             result = chr((ord(c)-97+key)%25+97)
#         else:
#             result+=c
#     print("Encrypted: ",result)
# elif choose==2:
#     for c in plan_text:
#         if c.isupper():
#             result = chr((ord(c)-65-key)%26+65)
#         elif c.isupper():
#             result = chr((ord(c)-97-key)%25+97)
#         else:
#             result+=c
#     print("Dycrypted: ",result)
# else:
#     print("Please select: 1 or 2...")






'''

import pandas as pd
from sklearn.preprocessing import OneHotEncoder,LabelEncoder
from sklearn.preprocessing import RobustScaler

data = pd.read_csv(r"D:\MLL.csv",encoding=False)

data[['Gender','Purchased']] = data[['Gender','Purchased']].astype('category')
data[['CustomerID','Salary','Age']] = data[['CustomerID','Salary','Age']].astype('int')
data[['City']] = data[['City']].astype('object')

le = LabelEncoder()
cols = data.select_dtypes(include=['category']).columns
for col in cols:
    data[col] = le.fit_transform(data[col])

ohe = OneHotEncoder(handle_unknown='ignore',sparse_output=False)
colss = 

data.select_dtypes(include=['object']).columns
encoded = ohe.fit_transform(data[colss])
a = pd.DataFrame(encoded,columns=ohe.get_feature_names_out(colss))
data = data.drop(colss,axis=1)
con = pd.concat([data,a],axis=1)

obj = RobustScaler()
colsss = con.select_dtypes(include=['int']).columns
scal = obj.fit_transform(con[colsss])
print(scal)'''




import pandas as pd
from sklearn.model_selection import train_test_split
import xgboost as xgb

data = pd.read_csv(r"D:\MMLL.csv",encoding='latin1')

X = data[['Gender','Purchased']]
y = data['Salary']
X_train,X_test,y_train,y_test = train_test_split(
    X,y,train_size=0.8,random_state=42,shuffle=False
)

dtrain = xgb.DMatrix(data=X_train,label=y_train)
dtest = xgb.DMatrix(data=X_test,label=y_test)
dval =  xgb.DMatrix(data=X_train,label=y_train)

param = {'objective':'reg:squarederror'}
model = xgb.train(param,dtrain)
pred = model.predict(dtest)

params = {
    'objective':'reg:squarederror',
    'eval_metric':'rmse'
}
models = xgb.train(
    params=params,
    dtrain=dtrain,
    evals=[(dtrain,'train'),(dtest,'eval')],
    early_stopping_rounds=10
)
pred = models.predict(dtest)

params = {
    'objective': 'reg:squarederror',
    'eval_metric':'rmse'
}
modelss = xgb.train(
    params=params,
    dtrain=dtrain,
    evals=[(dtrain,'train'),(dval,'val')],
    early_stopping_rounds=10
)
pred = modelss.predict(dtest,
    iteration_range=(0,modelss.best_iteration+1)
)

params = {
    'objective':'reg:squarederror',
    'eval_metrics':'rmse'
}
model = xgb.train(
    dtrain=dtrain,
    params=params,
    evals=[(dtrain,'train'),(dval,'val')],
    early_stopping_rounds=10,
    verbose_eval=True
)
pred = model.predict(dtest,
                     iteration_range=(0,model.best_iteration+1))
print(model.best_score)
print(pred)
print(model.best_ntree_limit)
print(dtest)

paras={
    'objective':'reg:squarederror',
    'eval_metrics':'rmse',
    'eta':0.1,
    'gamma':0.1,
    'lambda':2,
    'alpha':1,
    'subsample':0.8,
    'colsample_bytree':0.7,
    'max_depth':4
}
model = xgb.train(
    dtrain=dtrain,
    params=params,
    evals=[(dtrain,'train'),(dval,'val')],
    early_stopping_rounds=10,
    verbose_eval=True
)
pred = model.predict(dtest,
                    iteration_range=(0,model.best_iteration+1))


params = {
    'objective':'reg:squarederror',
    'eval_metric':'rmse',
    'eta':0.1,
    'gamma':0.1,
    'lambda':2,
    'alpha':1,
    'subsample':0.8,
    'colsample_bytree':0.7,
    'max_depth':4

}
model = xgb.cv(
    dtrain=dtrain,
    params=params,
    early_stopping_rounds=10,
    verbose_eval=True,
    num_boost_round=100,
    nfold=5,
    metrics='rmse'
)
print("Best RMSE at round:", model['test-rmse-mean'].idxmin())