#Python request API's:.

#Data fetch by requestAPI's:.

# Data use karna ho (analysis, pandas, loops) → .json() ka Python object hi best hai.
# Data ko store, share ya readable print karna ho → json.dumps() use karo.(real json format "double quote")

#https://jsonplaceholder.typicode.com/users
#https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd
#https://pokeapi.co/api/v2/pokemon/ditto
#https://jsonplaceholder.typicode.com/posts
#https://randomuser.me/api/


# import requests

# key = "7c32627979e9810c0e22984ee35c0ccb"
# url = f"http://api.openweathermap.org/data/2.5/weather?lat=31.456&lon=74.34&appid={key}&units=metric"
# a = requests.get(url)
# print(a)

# import requests

# url = "https://jsonplaceholder.typicode.com/users"
# a = requests.get(url)                                    #data access normally (in json python' ')
# print(a.json())




# import requests
# import json

# url = "https://jsonplaceholder.typicode.com/users"
# a = requests.get(url)                            #data convert from python object to "json format for save or read"
# b = a.json()
# c = json.dumps(b,indent=2)
# print(c)



# import requests
# import pandas as pd

# url = "https://jsonplaceholder.typicode.com/users"
# a = requests.get(url)
# b = a.json()                               #fix mindset when use f""{[]}"use single quotes in under object for access
# for users in b:
#      print(f"Name: {users['name']}")
#      print(f"Email: {users['email']}")
# data = pd.DataFrame(b)
# df = data[['name','email']]
# print(df)



# import requests

# url = "https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd"
# a = requests.get(url)
# b = a.json()
# print(b)

# import requests

# url = "https://jsonplaceholder.typicode.com/posts"
# a = requests.get(url)
# b = a.json()
# print(b)

# import requests

# url = "#https://randomuser.me/api/"
# a = requests.get(url)
# b = a.json()
# print(b)

# url = 'https://jsonplaceholder.typicode.com/users'
# a = requests.get(url)                                 #convert json format to python ditionary
# b = a.text
# c = json.loads(b)
# print(c)

#"Treat every project like real company task, not Kaggle challenge."

#DATA WRANGLING:. (Pre-Processing)'(data Mnipulation)

# Understand your data> Data loading/collect,Data reading,
# Fix data types>
#DATA CLEANING:.
# Handle missing values>
# Handle duplicates>
# Handle outliers> (IQR and Z-score) (del by (& and cap-clip)        Zscore: df-mean()/std()
# Correct inconsistencies>  (case sensitive)
# Integration   (concat/merge)
# Reduction/Optimization  (-Drop useless columns -Downcast numbers (int/float) -Convert strings to category)
# Validation (data cleaning already done)
# Export(df.to_save(r"E:\a.csv",index=False))

#Processing
# Scalling>  (Standardize/normalize data)   nrml:data-min()/max()-min()  and   stndrd: df-mean()/std()
# Encode categorical variables>  (one-hot encoding cover over all data -> get_dummies)




#DATA manipulation/wrangling/pre-processing:>  --> Data ko full clean karna.

#01: Data loading/collecting /selection
#02: Reading:
#03: Data Cleaning:
                  # Fix data types>
                  # Handle missing values>
                  # Handle duplicates>
                  # Handle outliers> (IQR and Z-score) (del by (& and cap-clip)     Zscore: df-mean()/std()
                  # Correct inconsistencies>  (case sensitive)
#04: Integration   (concat/merge)
#05: Reduction/Optimization  (-Drop useless columns -Downcast numbers (int/float) -Convert strings to category)
#06: Validation (data cleaning already done)                 
#07: Export(df.to_save(r"E:\a.csv",index=False))


                 
#DATA Processing:>  --> Data ko numerical standard mein lana for ai model.
                    #01: Feature Transformation  
                                          # Encode categorical variables>  (one-hot encoding cover over all data -> get_dummies)
                                          # Scalling>  (Standardize/normalize data)   nrml:data-min()/max()-min()  and   stndrd: df-mean()/std()
                                          # Mathematical Transformations
                                          # Descretization/Binning    

                    #02:Integration   (concat/merge)
                    #03:Reduction/Optimization  (-Drop useless columns -Downcast numbers (int/float) -Convert strings to category)
                    #04:Validation (data cleaning already done)                 
                    #05:Export(df.to_save(r"E:\a.csv",index=False))

#Feture Engineering:>  --> Model ki performance boost krny k liye new better features add krna + select krna.
                       #01: Feature Creation  (skip)
                       #02: Feature Transformation (ok)
                       #03: Feature Extraction   (optional)
                       #04: Feature Selection  ok just basic
                    


#Data Analyze:>
                       #01: EDA (Advanced)
                       #02: Statistical Analysis
                       #03: Feature Aanalysis
                       #04: insights and interpretation
                       #05: Visualization and Reporting (seaborn) next step




#Seaborn
#basic setup  set_style,context,plette
#uniberiate   histogram,boxplot,violin plot
#bevariate    scatterplot
#multivariat  heatmap 


#Sk-Learn
#01: Data splitting (training,testing,cross validation)
#02: Data Preprocessing (encode,scaling,impute,split)
#03: Model Selection / Building               
#       
# Regression Models 
# Linear/Multiple Regression
# Ridge Regression
# Lasso Regression
# ElasticNet.
# Polynomial Regression
# Decision Tree Regression
# Random Forest Regression.


# Classification Models (6)
# Logistic Regression
# Decision Tree Classifier
# Random Forest Classifier.


#04: Model Training
#05: Model Prediction
#06: Model Evaluation
#07: Model Improvements
#08: PipeLine
#09: Dimensionally Reduction
#10: Model Export and deployment







# 1. Feature Creation (New features banao from existing data)

# Numeric Feature Creation Deep
# Ratios (e.g., salary/age) → Library: Pandas + NumPy
# Differences → Library: Pandas + NumPy
# Mathematical transformations (log1p, box-cox, yeo-johnson) → Library: NumPy + SciPy (boxcox)
# Domain-specific aggregates (groupby mean/std/sum) → Library: Pandas

# Date/Time Feature Engineering Advanced
# Cyclic encoding (sin/cos) → Library: Pandas + NumPy
# Time differences → Library: Pandas
# Holiday/weekend flags → Library: Pandas + holidays

# Interaction Features Advanced
# Manual interactions (feature1 * feature2) → Library: Pandas
# Groupby interactions → Library: Pandas
# Polynomial interactions → Library: Sklearn PolynomialFeatures


# 2. Feature Transformation (Existing features ko modify/change karo)

# Categorical Encoding Advanced
# Frequency/Count → Library: Pandas or category-encoders
# Target/Mean encoding → Library: category-encoders.TargetEncoder
# Weight of Evidence (WOE) → Library: category-encoders.WOEEncoder
# James-Stein → Library: category-encoders

# High Cardinality Categorical Handling
# Feature hashing → Library: Sklearn FeatureHasher
# Rare label grouping → Library: feature-engine.RareLabelEncoder or Pandas
# Leave-one-out → Library: category-encoders

# Missing Values Advanced Handling
# MissingIndicator → Library: feature-engine.MissingIndicator
# Impute (mean/median/'Missing') → Library: feature-engine
# KNNImputer → Library: Sklearn

# Outlier Handling Advanced
# Winsorizer → Library: feature-engine.Winsorizer
# Arbitrary capping → Library: feature-engine.ArbitraryOutlierCapper
# Outlier flag → Library: Pandas + NumPy

# Binning/Discretization Advanced
# Optimal/monotonic binning → Library: feature-engine.OptimalBinning
# Decision tree bins → Library: feature-engine.DecisionTreeDiscretizer
# Quantile/uniform → Library: Pandas pd.qcut/pd.cut or Sklearn KBinsDiscretizer


# 3. Feature Extraction (High-dim se new compact features nikaalo)

# Text Feature Engineering
# TF-IDF vectors → Library: Sklearn TfidfVectorizer
# Length/word count → Library: Pandas str methods
# Sentiment → Library: TextBlob/VADER (optional)


# 4. Feature Selection (Best features choose karo)

# Feature Selection Integration
# Low variance/constant remove → Library: Sklearn VarianceThreshold
# Correlation filter → Library: Pandas corr()
# Model-based (tree importance) → Library: Sklearn SelectFromModel
# Mutual information → Library: Sklearn mutual_info_classif/regression
# Boruta → Library: boruta_py (optional



# XGBoost
# LightGBM
# CatBoost

#XGBoost, LightGBM, CatBoost, Stacking, Optuna, SHAP, Feature Engineering

# December
# Advanced sklearn(5)
# Feature Engineering(7)
# ML theory maths+stats..
# XGBoost/LightGBM/CatBoost full library=Stacking. (required ML parts)(7)
# Optuna + SHAP (4)
# Projects...

# 01. CREDIT RISK / DEFAULT PREDICTION / Financial Fraud Detection (Classification )
# CUSTOMER BEHAVIOR / CHURN PREDICTION
# TIME-AWARE REGRESSION
# Oil/Gas Production Forecasting (Regression – Gulf Energy Sector Relevant)
# Healthcare Patient Readmission Prediction (Classification/Regression Hybrid – Gulf Healthcare Sector Relevant)
# Stock Price Prediction
# Medical Image (Cancer detection)
# AI Powered Inventory Management System