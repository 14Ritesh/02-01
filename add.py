import sys

# print("script name: ", sys.argv[0])
# print("Arguments passed: ", sys.argv[1:])
# print(sys.argv)



# a = int(sys.argv[1])
# b = int(sys.argv[2])
# print(sys.argv)
# print("sum is: ", a+b)








# if len(sys.argv) != 3:
#     print("Usage: python add.py num1 num2")
# else:
#     a = int(sys.argv[1])
#     b = int(sys.argv[2])
#     print("sum is: ", a+b)










operation = sys.argv[1]
a = int(sys.argv[2])
b = int(sys.argv[3])

if operation == "add":
    print(a+b)

elif operation == "sub":
    print(a-b)

elif operation == "mul":
    print(a*b)

elif operation == "div":
    print(a/b)

else:
    print("invalid operation")