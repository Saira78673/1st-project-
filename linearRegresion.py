import numpy as np
from sklearn.linear_model import LinearRegression
 
x=np.array([500,1000,1500,200,2500])
y=np.array([5,10,15,2,25])

w=0
b=0
lr = 0.00000001
epoches = 500
# training 
for epoch in range(epoches):
    y_pred = w*x+b
    error=y_pred-y
    dw = (2/len(x))*np.dot(error , x)
    db = (2/len(x))*np.sum(error)
    w=w-lr*dw
    b=b-lr*db

print(f"w={w:4f}")
print(f"b={b:4f}")
print(f"Price for 3000 sqft = {w*30000+b:.2f}lakhs")