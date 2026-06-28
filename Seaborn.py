#Seaborn (Visualization-EDA Analysis)

#🔁 Simple Analogy:
#Data Science = Full hospital system (doctors, labs, medicine's, Medical Departments, administration)
#Machine Learning = Just the surgical unit — advanced, powerful, but focused.

'''
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = {
    "id":[2,4,6,8,10],
    "value":[20,40,50,60,80],
    "salary":[20000,25000,3,350000,50000],
    "rollno":[1,2,3,4,5000]
}
df = pd.DataFrame(data)
sns.set_context('talk')
sns.set_style('white')
sns.set_palette('coolwarm')
   
#Univariate
sns.histplot(df[['salary']],kde=True,bins='auto',color='skyblue')
plt.title()
plt.xlabel()
plt.ylabel()

sns.boxplot(data=df['salary','id'],color='red')
plt.title()
plt.xlabel()
plt.ylabel()

sns.violinplot(data=df[['salary','id']],color='red')
plt.title()
plt.xlabel()
plt.ylabel()

#Bivariatehe
sns.scatterplot(x=df['salary'],y=df['id'],s=100,color='red')
plt.title()
plt.xlabel()
plt.ylabel()

#Multivariate
a = df.corr(numeric_only=True)
sns.heatmap(a,cmap=True,fmt='.2f')
plt.title()
plt.xlabel()
plt.ylabel()


sns.setsns.histplot(df['id'],kde=True,bins='auto',color='red')
sns.boxplot(data=df['id'],color='red')
sns.violinplot(data=df['id'],color='red')

sns.scatterplot(x=df['id'],y=df['salary'],s=100,color='red')

a = df.corr(numeric_only=True)
sns.heatmap(a,cmap=True,fmt='.2f')'''

