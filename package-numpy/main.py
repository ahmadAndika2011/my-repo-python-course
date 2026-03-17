import numpy as np

vector = np.array([1, 2, 3])
print(vector)  # Output is [1 2 3], like a vector
# dan kita bisa melakukan perpangkatan atau operasi lain-lain pada setiap value di vector ini
# Output is [ 5 10 15], because every value we multipication with 5
print(vector*5)

matrix = np.array([(2, 9), (3, 4)])
print(matrix)
# Output is : Like a matriks 2x2
# [[2 9]
# [3 4]]

zeros = np.zeros([2, 2])
print(zeros)
# Output is : We create matriks 2x2 and all value in the matriks is zero 0
# [[0. 0.]
# [0. 0.]]