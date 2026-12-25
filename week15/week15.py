# def divide(a, b):
#     try:
#         print("Başlıyor")
#         result = a / b
#         print("Sonuç:", result)
#     except ZeroDivisionError:
#         print("Sıfıra bölünemez!")
#     print("Bitti")
#
# divide(10, 4)
# divide(5, 0)

# def readposint():
#     while True:
#         num = input("Enter a positive integer:")
#         try:
#             num = int(num)
#             if num > 0:
#                 return num
#             else:
#                 print("This is not a positive integer")
#         except ValueError:
#             print(num,"is not an integer")
#
# posnum = readposint()
# print("Yes",posnum,"is a positive integer")

# def calculate(text):
#     try:
#         split = text.split()
#         num1 = int(split[0])
#         num2 = int(split[2])
#         operator = "+-/*"
#         if len(split) != 3:
#             return "The string does not consist of three parts."
#         elif split[1] not in operator:
#             return "Not a valid operator."
#         else:
#             if split[1] == "+":
#                 numEnd = num1 + num2
#             elif split[1] == "-":
#                 numEnd = num1 - num2
#             elif split[1] == "*":
#                 numEnd = num1 * num2
#             elif split[1] == "/":
#                 numEnd = num1 / num2
#         return numEnd
#     except ValueError:
#         return "One of the arguments is not a number."
#     except ZeroDivisionError:
#         return "You cannot divide by 0"
#
# while True:
#     str = input("Operation (to quit press q):")
#     if str == "q":
#         break
#     print(calculate(str))

# def process(data, index):
#     try:
#         value = data[index]
#         result = 100 / value
#     except IndexError:
#         print("Geçersiz indeks")
#     except ZeroDivisionError:
#         print("Sıfıra bölme")
#     else:
#         print("Sonuç:", result)
#     finally:
#         print("İşlem tamam")
#
# nums = [4, 0, 5]
# process(nums, 0)
# process(nums, 1)
# process(nums, 7)

# def totalcost(prices,cart):
#     sum = 0
#     for item in cart:
#         try:
#             price = int(prices[item])
#             count = int(cart[item])
#             sum = sum + (price * count)
#         except ValueError:
#             print("Quantity of an item is not integer")
#         except KeyError:
#             print("The item is not in the price list")
#     print(sum)
#
# prices = {"elma": 10, "muz": 15, "armut": 20}
# cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}
# totalcost(prices, cart)