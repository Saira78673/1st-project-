import numpy as np
print("..//................Bonus Challange Advanced Operations ...............//..")
# Generate a 5×5 random matrix ranging from 1 to 101:
Matrix = np.random.randint(1,101 , size=(5,5))
# Replace all values greater than 80 with 80
arr = Matrix.copy() #using copy method to copy the original array to replace
arr[arr>80]=80
# printing Matrix
print("Original Array:\n",Matrix)
print("Maximum value:" , np.max(Matrix))
print("Minimum value:" , np.min(Matrix))
print("Relace values greater then 80 with 80:\n", arr)

print("..//................Thank You!...............//..")