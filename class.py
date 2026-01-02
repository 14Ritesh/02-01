# n = int(input("enter the no. of students: "))
# d = {}
# for i in range(n):
#     name = input("enter student name: ")
#     marks = input("enter the marks: ")
#     d[name] = marks
# while True:
#     name = input("enter student name to get the marks: ")
#     marks = d.get(name, -1)
#     if marks == -1:
#         print("Student not found")
#     else:
#         print("the marks of ", name , "are ", marks)
#     option = input("Do you want to find another student marks [Yes][No]: ")
#     if option == "No":
#         break
# print ("Thanks for using our application")











#Dictionary comprehension =====================================================================
# squares = {x:x*x for x in range (1,6)}
# print(squares)

# doubles = {x:2*x for x in range (1,6)}
# print(doubles)








#==============How to read multiple values from the keyboard in a single line=======================
# a,b = [int(x) for x in input("enter 2 no: ").split()]
# print("product is: ", a*b)








# a,b,c = [float(x) for x in input("enter 3 no: ").split(',')]
# print("The sum is: ", a+b+c)







s = ""
s1 = s.replace("difficulty", "easy")
print(s1)
#ALL OCCURENCE WILL BE REPLACED
s = "ababababababab"
s1=s.replace("a", "b")
print(s1)