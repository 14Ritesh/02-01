# def max_consecutive_ones(arr):
#     count = 0
#     max_count = 0

#     for i in arr:
#         if i == 1:
#             count += 1
#             max_count = max(max_count, count)
#         else:
#             count = 0

#     return max_count


# arr = [1, 1, 0, 1, 1, 1, 0, 1]
# print(max_consecutive_ones(arr))











# def sort_arr012(arr):
#     low = 0
#     mid = 0
#     high = len(arr) - 1

#     while mid <= high:
#         if arr[mid] == 0:
#             arr[low], arr[mid] = arr[mid], arr[low]
#             low += 1
#             mid += 1

#         elif arr[mid] == 1:
#             mid += 1

#         else:  # arr[mid] == 2
#             arr[mid], arr[high] = arr[high], arr[mid]
#             high -= 1

# arr = [2, 0, 2, 1, 1, 0]
# sort_arr012(arr)
# print(arr)



















# def commonElements(arr1, arr2, arr3):
#     i = j = k = 0
#     result = []
#     while i < len(arr1) and j < len(arr2) and k < len(arr3):
#         if arr1[i] == arr2[j] == arr3[k]:
#             result.append(arr1[i])
#             i += 1
#             j += 1
#             k += 1
#         elif arr1[i] < arr2[j]:
#             i += 1
#         elif arr2[j] < arr3[k]:
#             j += 1
#         else:
#             k += 1
#     return result
# arr1 = [1, 5, 10, 20, 40, 80]
# arr2 = [6, 7, 20, 80, 100]
# arr3 = [3, 4, 15, 20, 30, 70, 80, 120]
# print(commonElements(arr1, arr2, arr3)) 

