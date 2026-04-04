import numpy as np
print("..//................Task_7 : Reshaping ...............//..")
# Array from 1 to 12 using arrange()
Arr = np.arange(1,13)
#  3×4 matrix
new = Arr.reshape(3,4)
#  4×3 matrix
new1 = Arr.reshape(4,3)

# Print both reshaped arrays
print("Original Array:\n",Arr)
print( "Reshape array into 3×4 :\n ",new)
print( "Reshape array  into 4×3: \n",new1)
print("..//................Thank You!...............//..")