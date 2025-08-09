import numpy as np
 
data_type = [('name','S15'),('class',int),('height',float)]
students_details = [('Siam',9,42.10),('Hisham',9,42.12),('Sayan sir',12,43.12)]

#Create a structured array 
students = np.array(students_details,dtype=data_type)
print("Original array: ")
print(students)
print("Sort by Height")
print(np.sort(students, order="height"))