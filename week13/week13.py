from itertools import count


# def add_fruit(string):
#     count = {}
#     alphabet = "abcdefghijklmnoprstuvwxyz"
#     for char in string.lower():
#         if char in alphabet:
#             if char in count:
#                 count[char] += 1
#             elif char not in count:
#                 count[char] = 1
#     return count
# str = str(input("Please enter a sentence:"))
# chars = add_fruit(str)
# for i in sorted(chars):
#     print(i,chars[i])
# print("$")

# def add_fruit(inventory, fruit, quantity=0):
#     if fruit in inventory:
#         inventory[fruit] += quantity
#     elif fruit not in inventory:
#         inventory[fruit] = quantity
#
# new_inventory = {}
# add_fruit(new_inventory, 'strawberries', 10)
# print("strawberries" in new_inventory)
# print(new_inventory["strawberries"])
# add_fruit(new_inventory, 'strawberries', 25)
# print(new_inventory["strawberries"])
# add_fruit(new_inventory, "bananas")
# print(new_inventory["bananas"])

def translator(sentence):
    newSentence = ""
    words = sentence.split()
    englishPirate = {"sir":"matey","hotel":"fleabag inn","student":"swabbie","boy":"matey","madam":"proud beauty","professor":"foul blaggart","hello":"avast","students":"swabbies"}
    for word in words:
        if word not in englishPirate:
            newSentence += word + " "
        elif word in englishPirate:
            newSentence += englishPirate[word] + " "
    newNewSentence = ""
    for i in range(len(newSentence)-1):
        newNewSentence += newSentence[i]
    return newNewSentence
print(translator("hello there students"))
