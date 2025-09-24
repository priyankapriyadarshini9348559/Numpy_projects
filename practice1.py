#Create a 2D NumPy array of marks for 4 students in 3 subjects
import numpy as np
marks=np.array([[78, 85, 90],   
 [88, 92, 76],   
 [90, 80, 70],   
 [60, 75, 85]] )
print("marks of student2: ",marks[1])
print("marks of subject3: ",marks[0:,2])
print("first 2 students: ",marks[:2])
print("Last 2 subjects of all students: ",marks[:,1:])