#create a dictionary
students=[
{"id":1,"name":"Alice","subject":"Maths"},
{"id":2,"name":"John","subject":"English"},
{"id":1,"name":"Alice","subject":"Maths"},
{"id":3,"name":"Peter","subject":"Art"},
{"id":1,"name":"Alice","subject":"Maths"},
{"id":4,"name":"Peter","subject":"Science"},
{"id":4,"name":"Peter","subject":"Science"}
]
#remove the duplicates
unique_students=[]
seen=set()
for student in students:
    #convert the dictionary into a tuple
    student_tuple=tuple(student.items())
    if student_tuple not in seen:
        seen.add(student_tuple)
        #add the values into the dictionary
        unique_students.append(student)
#display the unique students
print("unique students are:")
for s in unique_students:
    print(s)