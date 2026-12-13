import numpy as np
array = np.array([1,2,3,4,5])
print(array)
print(type(array))
print(array[0])
print(array[1])
print(array[2])
print(array[3])
print(array[4])
array_2 = np.array([[1,2,3],
                  [4,5,6],
                  [100,200,300]])
print(array_2.shape)
array_3 = np.array([1,2,3,4,5,6,7,8,9,1,2,3,4,4,3,4,5,4,3,2,4,5,6,7,8,3,4,5,6,3,2,5,8,5],dtype='S')
print(array_3)
print(array_3.dtype)
data_type = [('fruit' , 'U10'),('quantity' , int),('price' , float)]
fruit_details = [('Apple', 10 , 30.5),('Mango' , 5 , 45),('Banana', 12 , 15.75)]
fruits = np.array(fruit_details,dtype=data_type)
print(fruits)
array_4 = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
new_array_4 = array_4.reshape(4,3)
print(new_array_4)
concate = np.concatenate((array,array_3))
print(concate)
array_5 = np.array([1,2,3,4,5,6,7,8,9,1,2,3,4,4,3,4,5,4,3,2,4,5,6,7,8,3,4,5,6,3,2,5,8,5])
find = np.where(array_5 == 4)
print(find)