import numpy as np
data_type = [('Name','S15'),('Age',int),('Height',float)]
student_details = [('Aarav',12,48.6),('James',10,43.2),('John',11,45.6),('Kumar',9,41.4)]
students = np.array(student_details,dtype=data_type)
print('Original Array of students:')
print(students)
print('Sorted in Descending order of height:')
print(np.sort(students,order='Height')[::-1])