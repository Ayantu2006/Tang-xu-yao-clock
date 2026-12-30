import turtle
import datetime


# 移动画笔
def move(distance):
    turtle.penup()
    turtle.forward(distance)
    turtle.pendown()


# 创建指针
def createHand(name, length):
    turtle.reset()
    move(-length * 0.1)
    turtle.begin_poly()
    turtle.right(90)
    turtle.forward(length * 0.1)
    turtle.left(90)
    turtle.forward(length)
    turtle.left(90)
    turtle.forward(length * 0.2)
    turtle.left(90)
    turtle.forward(length)
    hand = turtle.get_poly()
    turtle.register_shape(name, hand)


# 创建时钟表盘
def createClock(radius):
    turtle.reset()
    turtle.pensize(7)

    for i in range(60):
        move(radius)

        if i % 5 == 0:
            turtle.forward(20)
            move(-radius - 20)
        else:
            turtle.dot(5)
            move(-radius)

        turtle.right(6)


# 获取星期
def getWeekday(today):
    return ["周一", "周二", "周三", "周四",
            "周五", "周六", "周日"][today.weekday()]


# 获取日期
def getDate(today):
    return "%s年%s月%s日" % (
        today.year, today.month, today.day
    )


# 开始时钟
def startClock(second_hand, minute_hand, hour_hand, printer):
    today = datetime.datetime.today()

    second = today.second + today.microsecond * 1e-6
    minute = today.minute + second / 60
    hour = today.hour + minute / 60

    # 设置指针角度
    second_hand.setheading(6 * second)
    minute_hand.setheading(6 * minute)
    hour_hand.setheading(30 * hour)

    turtle.tracer(False)

    # 显示日期
    printer.clear()
    printer.penup()
    printer.goto(0, -140)
    printer.pencolor("green")
    printer.write(getWeekday(today), align='center',
                  font=('Courier', 14, 'bold'))

    printer.goto(0, -170)
    printer.pencolor("red")
    printer.write(getDate(today), align='center',
                  font=('Courier', 14, 'bold'))

    printer.goto(0, -200)
    printer.pencolor("black")
    printer.write(today.strftime("%H:%M:%S"),
                  align='center', font=('Courier', 14, 'bold'))

    turtle.tracer(True)

    turtle.ontimer(
        lambda: startClock(
            second_hand, minute_hand, hour_hand, printer
        ), 1000
    )


# 开始运行
def start():
    turtle.tracer(False)

    createClock(150)

    createHand("second_hand", 125)
    createHand("minute_hand", 100)
    createHand("hour_hand", 85)

    second_hand = turtle.Turtle()
    second_hand.shape("second_hand")

    minute_hand = turtle.Turtle()
    minute_hand.shape("minute_hand")

    hour_hand = turtle.Turtle()
    hour_hand.shape("hour_hand")

    printer = turtle.Turtle()
    printer.hideturtle()
    printer.penup()

    turtle.tracer(True)

    startClock(second_hand, minute_hand, hour_hand, printer)


if __name__ == "__main__":
    start()