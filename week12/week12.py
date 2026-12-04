# def combine_lists(list1, list2):
#     combined = list1 + list2
#     return combined
#
# a = [1, 2, 3]
# b = ["RED", "GREEN", "BLACK"]
# print(combine_lists(a, b))

# def print_common_elements(list1, list2):
#     for element in list1:
#         if element in list2:
#             print(element)
#
# list_a = [1,2,3,4,5]
# list_b = [3,4,5,6,7,]
# print_common_elements(list_a, list_b)

# def is_palindrome(list):
#     p=0
#     for i in range(len(list)):
#         if not(list[i] == list[-i - 1]):
#             print("Not Palindrome")
#             p += 1
#             break
#     if p==0:
#         print("Palindrome")
# list_a = [1,2,3,2,1]
# is_palindrome(list_a)

# def second_largest(list):
#     largest = max(list)
#     second_largest = 0
#     for element in list:
#         if not(element == largest):
#             if second_largest == 0 or element > second_largest:
#                 second_largest = element
#     return second_largest
# a = [10,3,8,10,2]
# print(second_largest(a))

# def filter_range(list):
#     newList = []
#     for i in range(len(list)):
#         if 10 <= list[i] <= 50:
#             newList.append(list[i])
#     return newList
# a = [5,10,25,50,51,33,8]
# print(filter_range(a))

# def string_interleaving(s1, s2):
#     result = ""
#     for i in range(len(s1)):
#         result = result + s1[i] + s2[i]
#     return result
# print(string_interleaving("CAT", "DOG"))

# def factorial(n):
#     factorial = 1
#     for i in range(n):
#         factorial = factorial * (i + 1)
#     return factorial
#
# def isStrong(n):
#     digits = []
#     total = 0
#     x = n
#     while not x==0:
#         digits.append(x % 10)
#         x = x//10
#     for i in digits:
#         total += factorial(i)
#     return total == n
# print(isStrong(145))

scores = []
Passed = 0
Failed = 0
score = 0
while True:
    score = int(input("Enter score:"))
    if score >= 60:
        scores.append(score)
        Passed = Passed + 1
    elif score >= 0 and score < 60:
        scores.append(score)
        Failed = Failed + 1
    elif score == -1:
        break
print("Passed:",Passed)
print("Failed:",Failed)
sum = 0
for i in scores:
    sum = sum + i
average = sum / len(scores)
print("Average:",average)
