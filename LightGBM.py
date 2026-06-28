#Light GBM (Gradient Boosting Machine)
                                    # is a tool which is used to optimize form of data before model training.

#🔁 Simple Analogy:
#Data Science = Full hospital system (doctors, labs, medicine's, Medical Departments, administration)
#Machine Learning = Just the surgical unit — advanced, powerful, but focused.



# import lightgbm as lgb
# lgb.Dataset (data load without sklearn)
# lgb.train() + basic params dictionary
# objective aur metric change karna (reg:squarederror, binary, multiclass, rank etc.)
# valid_sets=[(dtrain,'train'),(dval,'val')] + early_stopping_rounds
# verbose_eval, best_iteration, model.best_score, model.best_iteration
# Core hyperparameters (learning_rate, num_leaves, max_depth, feature_fraction, bagging_fraction, bagging_freq, min_data_in_leaf, lambda_l1, lambda_l2, min_split_gain)
# lgb.cv() — proper cross-validation (leakage-free)
# Optuna integration with lgb.train (objective function banao
# model.save_model() aur lgb.Booster().load_model()
# lgb.plot_importance() aur lgb.plot_tree()
# SHAP TreeExplainer with LightGBM (shap.TreeExplainer(model))
# Categorical features native handle in Dataset.
# Speed advantages proof vs XGBoost on large dataset
# Bonus: Histogram-based splitting, leaf-wise growth, GOSS, EFB



import pandas as pd
import lightgbm as lgb
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
import optuna
import shap

data = pd.read_csv(r"D:\PP_Project_4.csv",encoding='latin1')

X = data[['SalePrice','YrSold','Fence','KitchenQual']]
y = data['Utilities']
X_train,X_test,y_train,y_test = train_test_split(
    X,y,train_size=0.8,random_state=42,shuffle=False
)

#
Xtrain = lgb.Dataset(X_train,label=y_train)
Xtest = lgb.Dataset(X_test,label=y_test)
val = lgb.Dataset(X_test,label=y_test)


# Reg
params = {
    'objective':'regression',
    'metric':'rmse',
    'max_depth':-1,
    'learning-rate':0.1,
    'num_leaves':31,
    'feature_fraction':0.8,
    'bagging_fraction':0.8,
    'bagging_freq':5,
    'lambda_l2':1.2,
    'verbose':-1
}
model = lgb.train(
    params,
    Xtrain,
    valid_sets=[Xtrain,Xtest],
    valid_names=['train','valid']
)

#Classi
params = {
    'objective':'binary',
    'metric':'binary_logless',
    'max_depth':-1,
    'learning_rate':0.1,
    'lambda_l2':1.2,
    'verbose':-1,
    'feature_fraction':0.8,
    'bagging_fraction':0.8,
    'bagging_freq':5,
    'num_leaves':31
}
models = lgb.train(
    params,
    X_train,
    valid_sets=[Xtrain,Xtest],
    valid_names=['train','valid']
)

#
params = {
    'objective':'regression',
    'metric':'rmse'
}

params = {
    'objective':'binary',
    'metric':'binary_logless'
}
params = {
    'objective':'multiclass',
    'metric':'multi_logless',
    'num_class':3
}
params = {
    'objective':'lambdarank',
    'metric':'ndcg'
}


#
params = {
    'objective':'regression',
    'metric':'rmse',
    'learning_rate':0.1,
    'num_leaves':31
}
model = lgb.train(
    params,
    Xtrain,
    valid_sets=[Xtrain,Xtest],
    valid_names=['train','val'],
    callbacks=[lgb.early_stopping(50)]        #Early stopping ke baad best_iteration use karna zaroori hota hai
)

#
paams ={
    'objective':'binary',
    'metric':'auc',
    'learning_rate':0.1,
    'num_leaves':31
}
models = lgb.train(
    params,
    Xtrain,
    valid_sets=[Xtrain,Xtest],
    valid_names=['train','val'],
    callbacks=[lgb.early_stopping(50)],
    num_boost_round=500
)
pred = model.predict(X_test,num_iteration=model.best_iteration())

#
paams ={
    'objective':'regression',
    'metric':'rmse',
    'learning_rate':0.1,
    'num_leaves':31,
    'verbose':-1
}
models = lgb.train(
    params,
    Xtrain,
    valid_sets=[Xtrain,Xtest],
    valid_names=['train','val'],
    callbacks=[lgb.early_stopping(50)],
    num_boost_round=500,
    verbose_eval=50
)
pred = model.predict(X_test,num_iteration=model.best_iteration())

#
paams ={
    'objective':'binary',
    'metric':'auc',
    'learning_rate':0.1,
    'num_leaves':31,
    'verbose':-1
}
models = lgb.train(
    params,
    Xtrain,
    valid_sets=[Xtrain,Xtest],
    valid_names=['train','val'],
    callbacks=[lgb.early_stopping(50)],
    num_boost_round=500,
    verbose_eval=50
)
pred = model.predict(X_test,num_iteration=model.best_iteration())

#
params = {
    'objective':'regression',
    'metric':'rmse',
    'learning_rate':0.1,
    'max_depth':-1,
    'num_leaves':31,
    'feature_fraction':0.8,
    'bagging_fraction':0.8,
    'bagging_freq':5,
    'verbose':-1,
    'min_data_in_leaf':50,
    'lambda_l1':0.0,
    'lambda_l2':0.1,
    'min_split_gain':0.0
}
#
params = {
    'objective':'binary',
    'metric':'auc',
    'learning_rate':0.1,
    'max_depth':-1,
    'num_leaves':31,
    'feature_fraction':0.8,
    'bagging_fraction':0.8,
    'bagging_freq':5,
    'verbose':-1,
    'min_data_in_leaf':50,
    'lambda_l1':0.0,
    'lambda_l2':0.1,
    'min_split_gain':0.0
}


# CV
params = {
    'objective':'regression',
    'metric':'rmse',
    'learning_rate':0.1,
    'max_depth':-1,
    'num_leaves':31,
    'feature_fraction':0.8,
    'bagging_fraction':0.8,
    'bagging_freq':5,
    'verbose':-1,
    'min_data_in_leaf':50,
    'lambda_l1':0.0,
    'lambda_l2':0.1,
    'min_split_gain':0.0
}
model = lgb.cv(
    params,
    Xtrain,
    num_boost_round=50,
    nfold=5,
    verbose_eval=10,
    early_stopping_rounds=10,
    seed=10
)


#
def objective(trial):
    params = {
    'objective':'regression',
    'metric':'rmse',
    'leraning_rate':trial.suggest_float('learning_rate',0.01,0.3),
    'max_depth':trial.suggest_int('max_depth',3,15),
    'num_leaves':trial.suggest_int('num_leaves',20,150),
    'feature_fraction':trial.suggest_float('feature_fraction',0.6,1.0),
    'bagging_fraction':trial.suggest_float('bagging_fraction',0.6,1.0),
    'bagging_freq':trial.suggest_int('bagging_freq',1,10),
    'min_data_in_leaf':trial.suggest_int('min_data_in_leaf',20,100),
    'lambda_l1':trial.suggest_float('lambbda_l1',0.0,5.0),
    'lambda_l2':trial.suggest_float('lambda_l2',0.0,5.0),
    'boosting_type':'gbdt',
    'verbose':-1
}
    model = lgb.train(
        params,
        Xtrain,
        valid_sets=[val],
        verbal_eval=False,
        num_boost_round=50
    )

study = optuna.create_study(direction='minimize')  # regression => minimize RMSE
study.optimize(objective, n_trials=50)

#
model.save_model('link')
load = lgb.Booster()
model.load_model('link')

# Visualization(matplot)

# Tree plot
lgb.plot_tree(model,tree_index=0,figsize=(20,10),show_info=['split_gain','internal_value','internal_count','leaf_count'])
plt.show()

# Importance plot
lgb.plot_importance(model,importance_type='gain',max_num_features=10,figsize=(8,6))
plt.show()

#
ex = shap.TreeExplainer()
shap_value = ex.shap_values(Xtest)


# Categorical features native handle in Dataset(no need encoding manually)
categoral_features = ['kdc','kud']
Xtrainn = lgb.Dataset(X_train,label=y_train,categorical_feature=categoral_features)
Xtestt = lgb.Dataset(X_test,label=y_train,categorical_feature=categoral_features)


