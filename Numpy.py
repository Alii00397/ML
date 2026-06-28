#NumPy (Numerical Python)

#🔁 Simple Analogy:
#Data Science = Full hospital system (doctors, labs, medicine's, Medical Departments, administration)
#Machine Learning = Just the surgical unit — advanced, powerful, but focused.

#Dimensions of Array (1d, 2d, 3d to 32d only.)

'''import numpy as np
arr1d = np.array([1,2,3])
print(arr1d)

import numpy as np
arr2d = np.array([
    [1,2,3],
    [4,5,6],
    [4,5,6],
    [1,2,3],
    [4,5,6],
    [4,5,6]
])
print(arr2d)

# #rows & coloumns must be same in matrix, if we write multiple groups each groups same rows and coloumns.

import numpy as np
arr3 = np.array([
    [
        [1,2,3],
        [4,5,6],
        [6,7,8],                   
        [8,9,0],
        [11,55,77]
    ]
])

arr3d = np.array([
    [
        [1,2,3],
        [1,2,3],
    ],
        [
            [2,3,4],
            [4,5,6]
        ]
])
print(arr3)
print(arr3d)

import numpy as np
arr4 = np.array([
    [
        [
            [1,2,3,4],
            [1,2,3,4],
            [5,6,7,8],
            [11,22,33,44],
            [55,66,775,88]
        ]
    ]
])

arr4d = np.array([
    [
        [
            [1,2,3],
            [1,2,3]
        ]
    ],
    [
        [
            [1,2,3],
            [1,2,3]
        ]
    ]
])
print(arr4)
print(arr4d)


import numpy as np
arr1 = np.array([1,2,3,3,3,4,5])
arr2d = np.array([
    [1,2,3],
    [4,5,6]
])
arr3 = np.array([
    [
        [1,2,3],
        [4,5,6],
    ]
])
arr3d = np.array([
    [
        [1,2,3],
        [1,2,3]
    ],
    [
        [1,3,3],
        [1,2,3]
    ]
])
arr4d = np.array([
    [
        [
            [1,3,4],
            [1,2,3]
        ]
    ],
    [
        [
            [1,2,3],
            [3,4,5]
        ]
    ]
])
print(arr1)
print(arr2d)
print(arr3d)
print(arr4d)


#zeos, ones and full functions:

import numpy as np
arr1 = np.zeros([5])    # 0.0.0.0.0
arr2 = np.zeros([2,4])  # 2 rows, 4 coloumns in "0"
print(arr1)
print(arr2)

import numpy as np
arr2 = np.ones([4])     #1.1.1.1
arr3 = np.ones([3,4])   #3 rows and 4 coloumns in "1"
print(arr2)
print(arr3)

import numpy as np
arr = np.full([2,3],6)      #all digits will 6 in full f(x):
arr1 = np.full([3,4],5)     #all digits will 5 in full f(x):
print(arr)
print(arr1)

#arange and eye function:

import numpy as np
arr1 = np.arange(2,21,2)    #arange => start-stop-step in only (-,-,-)
arr2 = np.eye(4,5)          # eye => in (-,-)
print(arr1)
print(arr2)

#shape, size,dimension and data type & type conversion:

import numpy as np

arr1 = np.array([
    [
        [1,2,3,4],
        [5,6,7,8]
    ]
])
arr2 = np.array([
    [
        [1,2,3,4],
        [6,7,8,9]
    ]
])
a = arr1 + arr2
print(a)


import numpy as np
arr2d = np.array([
    [1,2,3,3],
    [5,4,5,6]
])
print(f"Rows,Coloumns: {arr2d.shape}")
print(f"Size: {arr2d.size}")
print(f"Dimension is: {arr2d.ndim}")
print(f"Data type: {arr2d.dtype}")

import numpy as np
arr3d = np.array([
    [
        [1,2,3],               #only 3d to so on...one matrix is <= at (matrices count,rows,coloumns)
        [4,5,6],
        [3,4,5]
    ],
    [
        [1,2,3],               #one matrix is=)
        [4,5,6]
    ]
])
print(f"Rows,Coloumns: {arr3d.shape}")
print(f"Size: {arr3d.size}")
print(f"Dimension is: {arr3d.ndim}")
print(f"Data type: {arr3d.dtype}")

#Operations applying in Array:

import numpy as np
arr1 = np.array([
    [
        [1,2,3],
        [4,5,6]
    ]                         
])                    #Not interconnected to each other=> Straight forward apply each opr. in every array element
print(arr1)
print(arr1 - 1)
print(arr1 + 5)
print(arr1 - 3)
print(arr1 * 2)

AGREGATION FUNCTIONS:

import numpy as np

arr = np.array([
    [
        [1,0,3],
        [4,5,6]
    ],
    [
        [1,2,3],
        [2,4,6]
    ]
])
print(np.sum(arr))

print(np.prod(arr))

print(np.max(arr))

print(np.min(arr))

print(np.argmax(arr))      #index (start from 0) location max. argument

print(np.argmin(arr))      #index (start from 0) location min. argument

print(np.all(arr))         #Output will True if all argumets are no-zero like(3,5,6,6)

print(np.mean(arr))        #sum of x/n: (Average) add (1,0,3,4,5,6,1,2,3,2,4,6) values and its answer divide by total number(12)

Variance:
import numpy as np
arr = np.array([4,8,12,16,20])    #sum of all values^2/n - (sum of all values/n)^2
print(np.var(arr))

Standard deviation:
import numpy as np
arr = np.array([10,20,30,40,50])  # sqrt(sum of all values^2/n - (sum of all values/n)^2))
print(np.std(arr))


#INDEXING
#index always start from 0, in 1d , 2d(only one block), 3d(multiple blocks start 0)

#Summary:.
#1d = only "i" for access in 1d location index, means [1,2,3,4] => print(arr1[3])
#2d = only "i,j" for access in 2d location index, means [[1,2,3,4],[5,6,7,8]] => print(arr1[2,3]), only one block in 2d(rows,coloums)
#3d = only "i,j,k" for access in 3d location index, means [[[1,2,3,4],[5,6,7,8]]],[[[1,2,3,4],[5,6,7,8]]] => print(arr1[1,1,0]), multiple block in 3d(block,rows,coloums)

import numpy as np
arr1 = np.array([1,2,3,4,5,6,7,8])
print(arr1[4])   #5

arr2 = np.array([
    [1,2,3,4],       #only one block in 2d,
    [6,7,8,9]
])
arr3 = np.array([
    [1,2,3],
    [4,5,6],         #only one block in 2d, no matter if multiple rows and coloumns
    [7,8,9],
    [11,22,33],
    [7,8,9],
    [7,8,9],
])
print(arr2[0,2])  #3
print(arr3[1,1])  #5

#In 3d every block must be same rows and coulmns otherwise "error"      #VIP
import numpy as np
arr4 = np.array([
    [
        [1,2,3],
        [4,5,6],     #"Multiple blocks in 3d array", one block array(arr4)
        [7,8,9]
    ]
])
print(arr4[0,2,1])   #8

arr5 = np.array([
    [
        [1,2,3],
        [5,6,7],
        [6,7,8]
    ],
    [
        [11,22,33],
        [55,66,77],
        [18,21,36]
    ],
    [
        [11,22,33],
        [515,76,707],
        [1,24,30]
    ]
])
print(arr5[0,1,0])     #5
print(arr5[1,1,1])     #66
print(arr5[1,0,2])     #33

#SLICING:.
#Summary:
#same as indexing but (to access sub part of a specific part)
#1d same simple/ 2d also same simple (to care -1 arguments use: 0: and :0)
#3d block_num:end_block,start_row:end_row,start_col:end_col => (1:1,1:2,2:3)  for range(1:2:2range)":"

import numpy as np
arr1 = np.array([10,20,30,40,50,60,70,80,90,100])
print(arr1[2:7:2])
print(arr1[:])

import numpy as np
arr1 = np.array([
    [1,2,3],
    [4,5,6]
])
print(arr1[1,0:2])  #4,5
print(arr1[:,2])    #3,6

import numpy as np
arr1 = np.array([
    [
        [1,2,3],
        [4,5,6],
        [7,8,9],
        [11,22,33]
    ],
    [
        [12,13,14],
        [15,16,17],
        [19,22,23],
        [24,25,26]
    ],
    [
        
        [33,44,55],
        [66,77,88],
        [111,122,123],
        [000,0,00]
    ]
])
print(arr1[1,1:,0])   #15,19,24

print(arr1[0:,1:,0])  #4,7,11 
                      #15,19,24
                      #66,111,000


# import numpy as np
# arr1 = np.array([1,2,3,4,5,6,7]) #indexing: 1d only one element can access in simple indexing i (without fancy) only one.
# print(arr1[0])


# import numpy as np
# arr1 = np.array([
#     [1,2,3,4],        #indexing: 2d only one element can access in simple (without fancy) i,j(rows,coloumns)
#     [5,6,7,8]
# ])
# print(arr1[1,2])


# import numpy as np
# arr1 = np.array([
#     [
#         [1,2,3],
#         [4,5,6],
#     ],
#     [
#         [7,8,9],
#         [11,22,33]
#     ],
#     [
#         [22,33,44],
#         [111,222,333]
#     ]

# ])
# print(arr1[2,1,0])
# print(arr1[0,1,1])
#---------------------

# import numpy as np
# arr1 = np.array([1,2,3,4,5,6,7,8,9,0])
# print(arr1[[2,3,5]])


# import numpy as np
# arr1 = np.array([1,2,3,4,5,5,6,7])
# print(arr1[1:8:2])

# import numpy as np

# arr1 = np.array([
#     [
#         [1,2,3],
#         [4,5,6],
#         [7,8,9]
#     ],
#     [
#         [11,22,33],
#         [44,55,66],
#         [77,88,99]
#     ],
#     [
#         [111,222,333],
#         [444,555,666],
#         [777,888,999]
#     ]
# ])
# print(arr1[0:,1,0:2])
# ---------------------
#  import numpy as np
# arr1 = np.array([
#     [12,33,55],
#     [11,77,88]
# ])
# print(arr1[[0,1],[1,1]])'''


#RESHAPING:.
#In this topic change array dimension in the form of "1d,2d(rows,coloumns), 3d(block,rows,coloumns)"=>
# each other from 1d to all, 2d to all, 3d to all.
#FLATTEN: 3d,2d into 1d only
#RAVEL: 3d,2d into 1d only
# -1 is automatic-------------------------------VIP   


'''import numpy as np 
arr1 = np.array([1,2,3,4,5,6,7,8])
re = arr1.reshape(2,4)
print(re)

import numpy as np 
arr2 = np.array([1,2,3,4,5,6,7,8])
re = arr2.reshape(1,2,4)
print(re)
                     
import numpy as np 
arr1 = np.array([
    [1,2,3],
    [4,5,6]
])
re = arr1.reshape(-1)
print(re)

import numpy as np 
arr1 = np.array([
    [1,2,3],
    [4,5,6]
])
re = arr1.reshape(1,3,-1)
print(re)

import numpy as np
arr1 = np.array([
    [
        [1,2,3],
        [4,5,6],
        [7,8,9]
    ],
    [
        [11,22,33],
        [44,55,66],
        [77,88,99]
    ],
    [
        [111,222,333],
        [555,666,777],
        [777,888,999]
    ]
])
re = arr1.reshape(-1)
print(re)

import numpy as np
arr1 = np.array([
    [
        [1,2,3],
        [4,5,6]
    ],
    [
        [11,22,33],
        [44,55,66]
    ],
    [
        [111,222,333],
        [555,666,777]
    ]
])
re = arr1.reshape(3,-1)
print(re)


import numpy as np
arr1 = np.array([
    [1,2,3],
    [4,5,6]                    # only convert into 1d
])
re = arr1.flatten()
print(re)

import numpy as np
arr1 = np.array([
    [1,2,3],
    [4,5,6]                      # only convert into 1d
])
re = arr1.ravel()
print(re)

INSERT:.

import numpy as np
arr = np.array([1,2,3,4,5,6,7,8])
arr1 = np.insert(arr,1,2)
print(arr1)

import numpy as np
arr = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9],
    [11,22,33]
])
arr1 = np.insert(arr,1,2,axis=0)
print(arr1)

import numpy as np
arr = np.array([
    [
        [1,2,3],
        [4,5,6]
    ],
    [
        [7,8,9],
        [11,22,33]
    ],
    [
        [44,55,66],
        [77,78,99]
    ]
])
arr1 = np.insert(arr,1,2,axis=0)            #VIP => In 3d axis=0 block, axis=1 rows, axis=2 coloumns  
print(arr1)

import numpy as np
arr = np.array([1,2,3,4,5])
arr1 = np.insert(arr,5,6)
arr2 = np.insert(arr,0,0)
print(arr2)

import numpy as np
arr = np.array([
    [1,2,3],
    [4,5,6]
])
arr1 = np.insert(arr,1,1,axis=0)
print(arr1)

import numpy as np
arr = np.array([
    [
        [1,2,3],
        [4,5,6]
    ],
    [
        [11,22,33],
        [66,77,88]
    ],
    [
        [00,99,88],
        [111,222,333]
    ]
])
arr1 = np.insert(arr,1,1,axis=0)
print(arr1)

import numpy as np
arr = np.array([
    [
        [1,2,3],
        [4,5,6]
    ],
    [
        [11,22,33],
        [66,77,88]
    ],
    [
        [00,99,88],
        [111,222,333]
    ]
])
arr1 = np.insert(arr,1,2,axis=1)
print(arr1)

import numpy as np
arr = np.array([
    [
        [1,2,3],
        [4,5,6]
    ],
    [
        [11,22,33],
        [66,77,88]
    ],
    [
        [00,99,88],
        [111,222,333]
    ]
])
arr1 = np.insert(arr,1,7,axis=2)
print(arr1)

import numpy as np
arr = np.array([1,2,3])
arr1 = np.insert(arr,1,[16,22],axis=0)                #also but each(r,c) be same
print(arr1)

import numpy as np
arr = np.array([
    [1,2,3],
    [5,6,7]                                           #also but eac(r,c)h be same
])
arr1 = np.insert(arr,1,[0,88,6],axis=0)
print(arr1)



import numpy as np
arr = np.array([
    [
        [1,2,3],
        [4,5,6]
    ],
    [
        [11,22,33],
        [66,77,88]
    ],
    [
        [00,99,88],                                  #also but each(r,c) be same
        [111,222,333]
    ]
])
arr1 = np.insert(arr,1,[55,88,66],axis=2)
print(arr1)


#APPEND:.
add at last something add

import numpy as np
arr = np.array([1,2,3,4])
arr1 = np.append(arr,[5])
print(arr1)

import numpy as np
arr = np.array([
    [1,2,3],
    [5,6,7],
    [8,9,0]
])
arr1 = np.append(arr,[[11,22,33]],axis=0)
print(arr1)

import numpy as np
arr = np.array([
    [1,2,3,2],
    [5,6,7,0],
    [7,8,9,0]
])
arr1 = np.append(arr,[[1],[1],[1]],axis=1)
print(arr1)


import numpy as np
arr = np.array([
    [
        [1,2,3],
        [4,5,6],
        [7,8,9]
    ],
    [
        [11,22,33],
        [44,55,66],
        [77,88,99]
    ],
    [
        [111,2222,333],
        [00,00,00],
        [45,67,63]
    ]
])
new = (                                                     #VVVVIIIPPP
    [
        [[123,456,789]],
        [[123,456,789]],
        [[123,456,789]]
    ]
)
arr1 = np.append(arr,new,axis=1)
print(arr1)



import numpy as np
arr = np.array([
    [
        [1,2,3],
        [4,5,6],
        [7,8,9]
    ],
    [
        [11,22,33],
        [44,55,66],
        [77,88,99]
    ],
    [
        [111,2222,333],
        [00,00,00],
        [45,67,63]
    ]
])
new = (                                                     #VVVVIIIPPP
    [
        [[123],[456],[789]],
        [[123],[456],[789]],
        [[123],[456],[789]]
    ]
)
arr1 = np.append(arr,new,axis=2)
print(arr1)



import numpy as np
arr = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])
arr1 = np.append(arr,[[11,22,33]],axis=0)
print(arr1)


CONCATENATE:.

import numpy as np
arr1 = np.array([
    [1,2,3],
    [4,5,6]
])
arr2 = np.array([
    [11,22,33],
    [11,12,14]
])
print(np.hstack((arr1,arr2)))


BROADCASTING:.

if size,dimension different and we want apply operations use broadcasting:

Dimensions match karte hoon (1d 1d) (2d 2d) if not then rule2:
Kisi ek dimension ka size 1 ho mean ksi ak ka size same ho 2usri array sy(to wo stretch ho sakta hai)
Dimension hi exist na karti ho (1D vs 2D) — NumPy usay adjust karta hai.


import numpy as np

arr1 = np.array([1,2,3,4])
arr2 = np.array([7,8,9,0])
result = arr1 + arr2
print(result)

import numpy as np
arr1 = np.array([
    [
        [1,2,3]
    ],
    [
        [3,4,5]
    ]
])
arr2 = ([9,8,5])
print(arr1+arr2)

import numpy as np
arr1 = np.array([1,2,3,4,5])
arr2 = np.array([
    [1,2,3,4,5]
])
print(arr1+arr2)

import numpy as np
arr1 = np.array([433,344,356])
arr2 = arr1*20/100
print(arr2)

import numpy as np
arr1 = np.array([123,665,345,887])
arr2 = arr1*90/100
print(arr2)

import numpy as np
arr1 = np.array([1,2,3])
arr2 = np.array([
    [
        [1,2,3],
        [2,3,4]
    ]
])
pr=arr1*arr2
print(pr)
print(pr.shape)

a = float(input("Enter number: "))
b = a**2
print(b)

class Students:
    print("\nAdding new Student in DataBase.")
    def __init__(self,name,clas,rol_no):            
        self.name = name
        self.clas = clas
        self.roll_no = rol_no
    ins_name = "\nApex University."

s1 = Students("Name: Subhan","Class: BSCS","RollNo: 3234")   
print(s1.ins_name)
print(s1.name)
print(s1.clas)
print(s1.roll_no)
'''
  
  






# 🔹 CatBoost – Core Topics (Industry Practical Points)

# Data Loading & Training
# Pool(data=X_train, label=y_train, cat_features=['Gender','Purchased'])
# CatBoostRegressor() / CatBoostClassifier() (sklearn style) ya train()

# Objectives & Metrics
# Auto detect (regression/classification)
# Metrics: 'RMSE', 'Logloss', 'AUC'

# Core Hyperparameters
# depth (6-10 common)
# learning_rate
# iterations (num_boost_round)
# l2_leaf_reg
# bagging_temperature
# random_strength

# Early Stopping & Validation
# eval_set=(X_val, y_val)
# early_stopping_rounds=50-100
# model.get_best_iteration()

# Cross-Validation
# Built-in cv ya sklearn se

# Hyperparameter Tuning
# Optuna ya grid search (focus: depth, learning_rate)

# Feature Importance & Explainability
# model.get_feature_importance()
# SHAP TreeExplainer (same code)

# Categorical Handling
# cat_features=[] direct (no encoding – biggest advantage!)

# Imbalanced Datasets
# class_weights ya auto_class_weights=True

# Model Save/Load & Predict
# model.save_model('file.cbm')
# CatBoost().load_model('file.cbm')
# Fast inference + less overfitting default

# Industry Advantage
# Messy categorical data pe best (banks/fintech top choice)


