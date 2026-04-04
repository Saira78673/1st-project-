import numpy as np
from sklearn.linear_model import LinearRegression

square_ft=[[2000],[2500],[3000],[4000]]
sale_price = [300000,350000,400000,450000,5000000]

model =LinearRegression()
model.fit(square_ft,sale_price)
m = model.coef_[0]
b = model.intercept_
print(f"Final Equation:Price={m}*SquareFt+{b}")
 
new_house = [[55000]]
predicted_price = model.predict(new_house)
print(f"Predicted price for 5500 sq ft:${predicted_price[0]:,.f}")
