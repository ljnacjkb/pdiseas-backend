from sklearn.linear_model import LogisticRegression
import numpy as np
import joblib

X=np.array([

# healthy
[55,60,40],
[50,70,50],
[48,80,55],
[45,75,60],

# possible risk
[20,180,150],
[18,200,160],
[25,170,140],
[22,190,155]

])

y=[

0,
0,
0,
0,

1,
1,
1,
1

]

model= LogisticRegression()

model.fit(
X,
y
)

joblib.dump(
model,
"models/model.pkl"
)

print(
"Training complete"
)