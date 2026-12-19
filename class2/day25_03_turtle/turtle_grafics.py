import turtle

t = turtle.Turtle()
t.speed(1)
t.pensize(2)
colors = ["red", "blue", "green", "yellow", "purple"]

for i in range(36):
    t.color(colors[i % len(colors)])

    for j in range(5):
        t.forward(150)
        t.right(144)

    t.right(10)

turtle.done()