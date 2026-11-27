# def fizz_buzz(num):
#     for n in range(1,num+1):
#         if n % 3 == 0 and n % 5 == 0:
#             print("FizzBuzz")
#         elif n % 3 == 0:
#             print("Fizz")
#         elif n % 5 == 0:
#             print("Buzz")
#         else:
#             print(n)
#
# fizz_buzz(16)

# def digit_sum(num):
#     newnum = num
#     sum = 0
#     while newnum > 0:
#         sum += newnum % 10
#         newnum = newnum // 10
#     return sum
#
# print(digit_sum(12345))

# def alternate_case(S):
#     newS = ""
#     for i in range(len(S)):
#         if i % 2 == 0:
#             newS = newS + S[i].upper()
#         else:
#             newS = newS + S[i].lower()
#     return newS
#
# print(alternate_case("Hello World"))

# def draw_polygon(t,sides,length):
#     for i in range(sides):
#         t.forward(length)
#         t.left(360/sides)
#
# import turtle
# wn = turtle.Screen()
# alex = turtle.Turtle()
# alex.pensize(3)
# alex.penup()
# alex.goto(-150,-30)
# alex.pendown()
# side = 3
# for color in ["red","green","blue"]:
#     alex.pencolor(color)
#     draw_polygon(alex,side,60)
#     side = side + 1
#     alex.penup()
#     alex.forward(120)
#     alex.pendown()
#
# wn.exitonclick()

# def filled_square(t,size,color):
#     t.fillcolor(color)
#     t.begin_fill()
#     for x in range(4):
#         t.forward(size)
#         t.left(90)
#     t.end_fill()
#
# import turtle
# wn = turtle.Screen()
# alex = turtle.Turtle()
# alex.penup()
# alex.goto(-165,-25)
# alex.pendown()
# for i in range(5):
#     if i % 2 == 0:
#         filled_square(alex,50,"red")
#     else:
#         filled_square(alex,50,"blue")
#     alex.penup()
#     alex.forward(70)
#     alex.pendown()
#
# wn.exitonclick()

# def draw_square(t,size):
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#
# import turtle
# wn = turtle.Screen()
# alex = turtle.Turtle()
# alex.pensize(2)
# for x in range(12):
#     draw_square(alex,80)
#     alex.left(30)
#
# wn.exitonclick()

def draw_square(t,size):
    for i in range(4):
        t.forward(size)
        t.left(90)

import turtle
wn = turtle.Screen()
alex = turtle.Turtle()
alex.penup()
alex.goto(-120,-120)
alex.pendown()
alex.speed(10)
for i in range(6):
    for j in range(6):
        if i % 2 == 0:
            if j % 2 == 0:
                alex.begin_fill()
                draw_square(alex,40)
                alex.end_fill()
            else:
                draw_square(alex,40)
        else:
            if j % 2 == 1:
                alex.begin_fill()
                draw_square(alex, 40)
                alex.end_fill()
            else:
                draw_square(alex, 40)
        alex.forward(40)
    alex.backward(240)
    alex.left(90)
    alex.forward(40)
    alex.right(90)

wn.exitonclick()