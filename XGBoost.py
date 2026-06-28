#eXtreme Gradient-Boost

#🔁 Simple Analogy:
#Data Science = Full hospital system (doctors, labs, medicine's, Medical Departments, administration)
#Machine Learning = Just the surgical unit — advanced, powerful, but focused.


# import xgboost as xgb
# xgb.DMatrix (data load without sklearn)
# xgb.train() + basic params dictionary
# objective aur eval_metric change karna (reg:binary:multi:rank)
# evals=[(dtrain,'train'),(dval,'val')] + early_stopping_rounds
# verbose_eval, best_iteration, best_score, best_ntree_limit
# Core hyperparameters (eta, max_depth, subsample, colsample_bytree, gamma, lambda, alpha)
# xgb.cv() — proper cross-validation (leakage-free).
# Optuna integration with xgb.train (objective function banao)
# model.save_model() aur xgb.Booster().load_model()
# xgb.plot_importance() aur xgb.plot_tree()
# SHAP TreeExplainer with XGBoost (shap.TreeExplainer(model))
# scale_pos_weight for imbalanced classification
# Custom objective + custom eval function (bonus millions level)..
# Stacking XGBoost + LightGBM + CatBoost (final model)

                                #Only input numeric values:


#01: Dtrain
# import pandas as pd
# from sklearn.model_selection import train_test_split
# import xgboost as xgb

# data = pd.read_csv(r"D:\MMLL.csv",encoding='latin1')

# X = data[['Gender','Purchased','CustomerID']]
# y = data['Salary']
# X_train,X_test,y_train,y_test = train_test_split(
#     X,y,train_size=0.8,random_state=42,shuffle=False
# )

# dtrain = xgb.DMatrix(data=X_train, label=y_train)
# dval = xgb.DMatrix(data=X_test,label=y_test)

# 2: xgb.train()
# programs = {'objective':'reg:squarederror'}             #objective = what's the goal of model
# model = xgb.train(programs,dtrain)
# pred = model.predict(dtest)

# 3: Eval Matrix
# params = {
#     'objective':'reg:squarederror',
#     'eval_metric':'rmse'
# }
# models = xgb.train(
#     params=params,
#     dtrain=dtrain,
#     evals=[(dtrain,"train"),(dtest,"eval")]
# )
# pred = models.predict(dtest)



''''
import pandas as pd
from sklearn.model_selection import train_test_split
import xgboost as xgb
import optuna
import matplotlib.pyplot as plt
import shap as sh

data = pd.read_csv(r"D:\MMLL.csv",encoding='latin1')

X = data[['Gender','Purchased','CustomerID']]
y = data['Salary']
X_train,X_test,y_train,y_test = train_test_split(
    X,y,train_size=0.8,random_state=42,shuffle=False
)

#
dtrain = xgb.DMatrix(data=X_train,label=y_train)
dtest = xgb.DMatrix(data=X_test,label=y_test)
dval = xgb.DMatrix(data=X_test,label=y_test)


param = {'objective':'reg:squarederror'}
model = xgb.train(param,dtrain)
pred = model.predict(dtest)

#Regression:.
params = {
    'objective':'reg:squarederror',
    'eval_metric':'rmse'
}

#Classification:.
params = {
    "objective":"binary:logistic",
    "eval_metric":"auc"
}


model = xgb.train(
    params=params,
    dtrain=dtrain,
    evals=[(dtrain,'train'),(dtest,'eval')],
    early_stopping_rounds=10         #Early stopping ke baad best_iteration use karna zaroori hota hai
)
pred = model.predict(dtest)

#
params = {
    'objective':'reg:squarederror',
    'eval_metric':'rmse'
}
model = xgb.train(
    params=params,
    dtrain=dtrain,
    evals=[(dtrain,'train'),(dval,'val')],
    early_stopping_rounds=10
)
pred = model.predict(dtest,
    iteration_range=(0,model.best_iteration+1)
)

#
params = {
    'objective':'reg:squarederror',
    'eval_metric':'rmse'
}
models = xgb.train(
    params=params,
    dtrain=dtrain,
    evals=[(dtrain,'train'),(dval,'val')],
    early_stopping_rounds=10,
    verbose_eval=True
)
pred = models.predict(dtest,
    iteration_range=(0,models.best_iteration+1)
)
print(models.best_iteration)
print(pred)

print(models.best_score)
print(dtest)
print(pred)

print(models.best_ntree_limit)
print(dtest)
print(pred)

#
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
model = xgb.train(
    params=params,
    dtrain=dtrain,
    evals=[(dtrain,'train'),(dval,'val')],
    early_stopping_rounds=10,
    verbose_eval=True
)
pred =model.predict(
    dtest,itration_range=(0,model.best_iteration+1)
)
print(pred)

#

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
    params=params,
    dtrain=dtrain,
    early_stopping_rounds=10,
    verbose_eval=True,
    nfold=5,
    num_boost_round=100,
    metrics='rmse'
)



# Optuna → “best model kaise banaye”
import optuna
import xgboost as xgb

def objective(trial):
    params = {
        'objective':'reg:squarederror',
        'eval_metric':'rmse',
        'eta':trial.suggest_float('eta', 0.01, 0.3),
        'subsample':trial.suggest_float('subsample', 0.5, 1.0),
        'max_depth':trial.suggest_int('max_depth', 3, 12),
        'colsample_bytree':trial.suggest_float('colsample_bytree', 0.5, 1.0)
    }

    cv_results = xgb.cv(
        dtrain=dtrain,
        params=params,
        nfold=5,
        num_boost_round=300,
        early_stopping_rounds=50,
        verbose_eval=False
    )

    return cv_results['test-rmse-mean'].iloc[-1]

study = optuna.create_study(direction="minimize")
study.optimize(objective, n_trials=30)

print(study.best_params)
print(study.best_value)


#
def objective(trial):
    params = {
        'objective':'reg:squarederror',
        'eval_metric':'rmse',
        'eta':trial.suggest_float('eta', 0.01, 0.3),
        'subsample':trial.suggest_float('subsample', 0.5, 1.0),
        'max_depth':trial.suggest_int('max_depth', 3, 12),
        'colsample_bytree':trial.suggest_float('colsample_bytree', 0.5, 1.0)
    }

    cv_results = xgb.cv(
        dtrain=dtrain,
        params=params,
        nfold=5,
        num_boost_round=300,
        early_stopping_rounds=50,
        verbose_eval=False
    )

    return cv_results['test-rmse-mean'].iloc[-1]

study = optuna.create_study(direction="minimize")
study.optimize(objective, n_trials=30)

print(study.best_params)
print(study.best_value)

#new before models's save
best_params = study.best_params
best_params['objective'] = 'reg:squarederror'
best_params['eval_metric'] = 'rmse'
#imp
model = xgb.train(
    params=best_params,
    dtrain=dtrain,
    num_boost_round=300
)
model.save_model(r'link')
load = xgb.Booster()
model.load_model(r'link')



def objective(trial):
    params = {
    'objective':'reg:squarederror',
    'eval_metric':'rmse',
    'eta':trial.suggest_float('eta',0.01,0.3),
    'max_depth':trial.suggest_int('max_depth',3,12),
    'subsample':trial.suggest_float('subsample',0.5,1.0),
    'colsample_bytree':trial.suggest_float('colsample_bytree',0.5,1.0)
    }
    cv_results = xgb.cv(
        params=params,
        dtrain=dtrain,
        early_stopping_rounds=50,
        nfold=5,
        num_boost_round=300,
        verbose_eval=False
    )
    return cv_results['test-rmse-mean'].iloc[-1]
study = optuna.create_study(direction='minimize')
study.optimize(objective,n_trials=30)
print(study.best_trials)
print(study.best_params)

best_params = study.best_params
best_params['objective'] = 'reg:squarederror'
best_params['eval_metric'] = 'rmse'
model = xgb.train(
    params=best_params,
    dtrain=dtrain,
    num_boost_round=100,
)
model = model.save_model(r"D:\ma.json")
load = xgb.Booster()
load.load_model(r"D:\ma.json")

#
plt.figure(figsize=(10,6))
xgb.plot_importance(load,importance_type='gain')
plt.title('Model')
plt.show()


#

def objective(trial):
    params = {
        'objective':'reg:squarederror',
        'eval_metric':'rmse',
        'eta':trial.suggest_float('eta',0.03,0.3),
        'subsample':trial.suggest_float('subsample',0.5,1.0),
        'colsample_bytree':trial.suggest_float('colsample_bytree',0.5,1.0),
        'max_depth':trial.suggest_int('max_depth',3,12),
        'scale_pos_weight': 5   #-ve / +ve 
    }

    cv_results = xgb.cv(
        params=params,
        dtrain=dtrain,
        verbose_eval=False,
        early_stopping_rounds=50,
        nfold=5,
        num_boost_round=300
    )
    return cv_results['test-rmse-mean'].iloc[-1]
study = optuna.create_study(direction='minimize')
study.optimize(objective,n_trials=30)
print(study.best_params)
print(study.best_value)
best_params = study.best_params
best_params['objective'] = 'reg:squarederror'
best_params['eval_metric'] = 'rmse'
model = xgb.train(
    params=best_params,
    dtrain=dtrain,
    num_boost_round=100
)
model.save_model()
load = xgb.Booster()
model.load_config()

exp = model.TreeExplainer()
shap_values = exp.shap_values(X_test)

plt.figure(figsize=(10,6))
xgb.plot_importance(load,importance_type='gain')
plt.title("Model")
plt.show()
# 'scale_pos_weight': 5  ==> if in a column 2 -ve entries and 8 +ve (-ve / +ve) = 5 (depends on)




import pandas as pd
import xgboost as xgb
import optuna
import shap
import matplotlib.pyplot as plt


data = pd.read_csv(r"D:\MMLL.csv",encoding='latin')

X = data[['Gender','Purchased','CustomerID']]
y = data['Salary']
X_train,X_test,y_train,y_test = train_test_split(
    X,y,train_size=0.8,random_state=42,shuffle=False
)

dtrain = xgb.DMatrix(X_train,label=y_train)
dtest = xgb.DMatrix(X_test,label=y_test)
dval = xgb.DMatrix(X_train,label=y_train)


# params = {
#     'objective':'reg:squarederror',
#     'eval_metric':'rmse'
# }
# model = xgb.train(params,dtrain)
# pred = model.predict(dtest)

# params = {
#     'objective':'reg:squarederror',
#     'eval_metric':'rmse'
# }
# model = xgb.train(
#     params=params,
#     dtrain=dtrain,
#     evals=[(dtrain,'train'),(dtest,'eval')],
#     early_stopping_rounds=10
# )
# pred = model.predict(dtest)


# params = {
#     'objective':'reg:squarederror',
#     'eval_metric':'rmse'
# }
# model = xgb.train(
#     params=params,
#     dtrain=dtrain,
#     evals=[(dtrain,'train'),(dval,'val')],
#     early_stopping_rounds=10,
#     verbose_eval=True
# )
# pred = model.predict(dtest,
#                     iteration_range=(0,model.best_iteration+1))
# print(model.best_iteration)
# print(pred)
# print(dtest)

# print(model.best_score)
# print(pred)
# print(dtest)


# params = {
#     'objective':'reg:squarederror',
#     'eval_metric':'rmse',
#     'eta':0.1,
#     'gamma':0.1,
#     'lambda':1,
#     'alpha':2,
#     'subclass':0.8,
#     'colsample_bytree':0.7,
#     'max_depth':4
# }
# model = xgb.train(
#     params=params,
#     dtrain=dtrain,
#     evals=[(dtrain,'train'),(dval,'val')],
#     early_stopping_rounds=10
# )
# pred = model.predict(dtest,
#                      iteration_range=(0,model.best_iteration+1))


# params = {
#     'objective':'reg:squarederror',
#     'eval_metric':'rmse',
#     'eta':0.1,
#     'gamma':0.1,
#     'lambda':1,
#     'alpha':2,
#     'subsample':0.8,
#     'colsample_bytree':0.7,
#     'max_depth':4
# }
# model = xgb.cv(
#     params=params,
#     dtrain=dtrain,
#     # evals=[(dtrain,'train'),(dval,'val')],
#     early_stopping_rounds=10,
#     verbose_eval=True,
#     num_boost_round=100,
#     nfold=5,
#     metrics='rmse'
# )
# print(model)


def objective(trial):
    params = {
        'objective':'reg:squarederror',
        'eval_metric':'rmse',
        'eta':trial.suggest_float('eta',0.03,0.1),
        'colsample_bytree':trial.suggest_float('colsample_bytree',0.5,1.0),
        'max_depth':trial.suggest_int('max_depth',3,12),
        'subclass':trial.suggest_float('subclass',0.5,1.0)
    }
    cv_results = xgb.cv(
        params=params,
        dtrain=dtrain,
        evals=[(dtrain,'train'),(dval,'val')],
        nfold=5,
        early_stopping_rounds=100,
        num_boost_round=30,
        verbose_eval=True
    )
    return cv_results['test-rmse-mean'].iloc[-1]
study = optuna.create_study(direction='minimize')
study.optimize(objective,n_trials=30)
print(study.best_params)
print(study.best_value)


best_params = study.best_params
best_params['objective'] = 'reg:squarederror'
best_params['eval_metric'] = 'rmse'
model = xgb.train(
    params=best_params,
    dtrain=dtrain,
    num_boost_round=30
)
model.save_model(link)
load = xgb.Booster()
model.load_model(link)

plt.figure(figsize=(10,6))
xgb.plot_importance(load,importance_type='gain')
plt.title('model')
plt.show()
'''