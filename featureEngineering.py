# Feature Engineering:.

#🔁 Simple Analogy:
#Data Science = Full hospital system (doctors, labs, medicine's, Medical Departments, administration)
#Machine Learning = Just the surgical unit — advanced, powerful, but focused.





# 1: Feature Creation

# Ratios, differences
# Interaction features
# Groupby aggregations
# Domain logic features
# Libraries: Pandas, NumPy

# 2: Date & Time FE

# (Industry critical)
# Date decomposition
# Cyclic encoding
# Lag features
# Rolling statistics
# Libraries: Pandas, NumPy

# 3: Categorical Encoding

# Frequency encoding
# Target encoding (CV-safe)
# Rare category grouping
# Libraries: Pandas, category-encoders

# 4: Missing & Outliers

# Missing indicators
# Median/constant imputation
# Outlier capping
# Outlier flags
# Libraries: Pandas, feature-engine

# 5: Feature Transformation

# Log / Yeo-Johnson
# Skewness reduction
# Robust scaling (where needed)
# Libraries: NumPy, Sklearn

# 6: Feature Binning

# Quantile binning
# Tree-based binning
# Monotonic bins
# Libraries: Pandas, Sklearn

# 7: Feature Selection

# Correlation filter
# Mutual information
# Tree-based importance
# RFE (optional)
# Libraries: Sklearn

# 8: Pipelines & Leakage Control

# ColumnTransformer
# Custom transformers
# End-to-end pipelines
# Libraries: Sklearn

# 9: Model-Aware FE

# FE for XGBoost / LightGBM
# Monotonic constraints
# Missing handling strategy

# 10: Explainability-Guided FE

# SHAP importance
# Remove noisy features
# Iterate FE
# Libraries: SHAP

