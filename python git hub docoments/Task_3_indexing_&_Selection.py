import numpy as np
print("..//................Task_3 : Indexing and Selection...............//..")
arr =np.array ([[10,20,30],
       [40,50,60],
       [70,80,90]])

#  Print the element 50
print("The element 50 : ",arr[1,1])
#  Print the second row
print("The second row : ",arr[1])
#  Print third column
print("Third column:",arr[:, 2])
#  Select all values greater than 40 & print them
arr1 = arr[arr>40]
print("Values greater than 40 : ",arr1)

print("..//................Thank You!...............//..")