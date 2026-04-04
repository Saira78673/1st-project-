import numpy as np
print("..//................Task_6 : Statistical Funtions ...............//..")

# Generate 20 random numbers between 1 and 100:

A = np.random.randint(1,100 , size=20)
print("DATA : ",A)
print("MEAN : ",np.mean(A))
print("MEDIAN : ",np.median(A))
print("Standard Deviation : ",np.std(A))
print("Maximum Value : ",np.min(A))
print("Minimum Value : ",np.max(A))
print("..//................Thank You!...............//..")