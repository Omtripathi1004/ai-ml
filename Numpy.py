import numpy as np

arr = [10,45,67,78,90]
arr1 = np.array(arr)
print(arr1)

arr2 = [12.4,67.4,87.9,78.4,90.1]
arr3 = np.array(arr2)
print(arr3)

arr4 = ["om","raj","rahul","dev","ash"]

arr5 = np.array(arr4)

print(arr5)

a = np.array([10,20,30,40,50])
print(a)

b = np.array([[10,20,30],[40,50,60]])
print(b)

c = np.array([[[1,2],[3,4]],
              [[5,6],[7,6]]])
print(c.ndim)
print(c.shape)

d = np.array([[[[1,2],[5,6]]],
               [[[3,4],[7,8]]]])
print(d.ndim)

e = np.array([[[[[1,3],[8,9]]]],
              [[[[7,6],[9,3]]]]])

print(e)
print(e.ndim)
print(e.shape)
print(e.size)
print(e.dtype)
print(e.astype(float))