# Writing multiple employee records to a CSV file

# import csv

# with open("emp.csv", "w", newline="") as f:
#     writer = csv.writer(f)   # returns csv writer object

#     # Writing header row
#     writer.writerow(["ENO", "ENAME", "ESAL", "EADDR"])

#     n = int(input("Enter Number of Employees: "))

#     for i in range(n):
#         print(f"\nEnter details of Employee {i+1}")

#         eno = input("Enter Employee No: ")
#         ename = input("Enter Employee Name: ")
#         esal = input("Enter Employee Salary: ")
#         eaddr = input("Enter Employee Address: ")

#         writer.writerow([eno, ename, esal, eaddr])

# print("Total Employees data written to csv file successfully")













#==================reading data from csv file==========================
# import csv
# f = open("emp.csv", "r")
# r = csv.reader(f)
# data = list(r)

# for line in data:
#     for word in line:
#         print(word, "\t", end='')
#     print()













# 1.  rstrip() = to remove spaces at right hand side 
# 1.  lstrip() = to remove spaces at left hand side 
# 1.  strip() = to remove spaces both sides

# programming = input("enter your programming name: ") 
# p_name = programming.rstrip()
# if p_name == 'Python':
#     print(p_name)
# elif p_name == 'Java':
#     print(p_name)
# elif p_name == 'cpp':
#     print(p_name)
# else:
#     print("not given")













# s = [i*i for i in range(1,11)]
# print(s)


# val = [2**i for i in range(1,11)]
# print(val)


# val1 = [i for i in s if i%2==0]
# print(val1)














# v = ['a', 'e', 'i', 'o', 'u']
# w = input("enter the word where we will search the vowels: ")
# found = []
# for i in w:
#     if i in v:
#         if i not in found:
#             found.append(i)
# print('found vowels = ', found)
# print('Unique vowels = ', len(found), 'from the given word= ', w)












#WAP to take dict from the keyboard and print the sum of values

# d = eval(input("enter dict: "))
# s = sum(d.values())
# print("sum: ", s)











