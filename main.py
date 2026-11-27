
import turtle
# бібліотека для генерування випадкових чисел
import random 
# бібліотека з математичними функціями, зокрема синусом sin()
import math




# Створюємо екран для малювання
screen = turtle.Screen()
screen.title("Олімпійські кільця")
screen.bgcolor("white")
screen.setup(width=900, height=700)

pen = turtle.Turtle()
pen.speed(5)
pen.pensize(3)

# Сховати курсор черепашки
pen.hideturtle()

# Дозволяємо використовувати кольори RGB
screen.colormode(255)




# Зовнішній цикл для 5 ліній
# Малюємо 5 горизонтальних хвилястих ліній (синусоїд)
for line in range(5):
    # Випадковий (рандомний) колір лінії, три виклики створюють три складові кольору RGB (червоний, зелений, синій)
    pen.color(
        random.randint(0, 255),
        random.randint(0, 255),
        random.randint(0, 255)
    )

    # Висота кожної лінії. кожна наступна синусоїда розташовується на 45 пікселів нижче попередньої
    base_y = 280 - line * 45



    # Внутрішній цикл — малюємо хвилю
    # Починаємо зліва
    # Довжина синусоїди
    for x in range(-120, 121, 2): 

        # Обчислюємо висоту хвилі
        y = base_y + 45 * math.sin(x * 0.04)

        if x == -120:
            pen.penup()
            pen.goto(x, y)
            pen.pendown()
        else:
            pen.goto(x, y)



# Олімпійські кільця
pen.speed(5)
pen.pensize(4)

# Кольори кілець
colors = ["blue", "black", "red", "yellow", "green"]

# Координати центрів кілець
positions = [
    (-100, -180),
    (0, -180),
    (100, -180),
    (-50, -230),
    (50, -230)
]

# Цикл малювання п'яти кілець
for i in range(5):
    pen.penup()
    pen.goto(positions[i])
    pen.pendown()

    pen.color(colors[i])
    pen.circle(45)



turtle.done()
