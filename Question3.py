#Create a Numpy array of shape(5,5) filled with random integers betweeb 1-100
import numpy as np 
array_shape = np.random.randint(1, 100, size=(5,5))
print(array_shape)

#Indexing and slicing
print("Slicing for row 0, col 0:", array_shape[0, 0])
print("Slicing for row 2, col 3:", array_shape[2,3])
print("Slicing for first row:", array_shape[0,1])
print("Slicing for st column:", array_shape[:, -1])
print("Sub-matrix:", array_shape[0:3, 0:4])

#Boolean indexing to filter values greater than 50. 
mask = array_shape > 50
print(mask)
print(array_shape[mask])

#Transpose the array
print(array_shape.T)

#Use universal functions to compute square root, mean, and standard deviation of the array
print(f"Square root of Array: {np.sqrt(array_shape)}")
print(f"Mean of Array: {np.mean(array_shape)}")
print(f"Standard Deviation of Array: {np.std(array_shape)}")