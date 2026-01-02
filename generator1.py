#===========================GNERATOR==============================

# def myname():                   #called function
#     yield 'r'
#     yield 'i'
#     yield 't'
#     yield 'e'
#     yield 's'
#     yield 'h'

# output = myname()               #calling function
# print(next(output))
# print(next(output))
# print(next(output))
# print(next(output))
# print(next(output))
# print(next(output))
# print(type(output))







#=====================LAMBDA FUNC====================
# square = lambda x : x*x
# print(square(5)) 







# num = [1,2,3,4,5]
# sq = list(map(lambda x: x*x, num))
# print(sq)







# names = ["python", "ai", "ml"]
# result = list(map(lambda x: x.upper(), names))
# print(result)









# num = [1,2,3,4,5,6]
# evens = list(filter(lambda x: x%2 == 0, num))
# print(evens)








# names = ["Python", "AI", "Data", "Science"]
# result = list(filter(lambda x: len(x) > 4, names))
# print (result)









# from functools import reduce
# num = [1,2,3,4,5,6]
# total = reduce(lambda x, y: x + y, num)
# print(total)










# Combined Example (map + filter + reduce)
 
from functools import reduce
numbers = [1, 2, 3, 4, 5, 6]
result = reduce(
    lambda x, y: x + y,
    map(lambda x: x * x, filter(lambda x: x % 2 == 0, numbers))
)
print(result)


