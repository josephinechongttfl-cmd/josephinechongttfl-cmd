import turtle, random
screen, draw, score_writer = turtle.Screen(), turtle.Turtle(), turtle.Turtle()
draw.speed(0)
draw.hideturtle()
score_writer.hideturtle()
screen.tracer(0, 0)
screen.setup(width=410, height=650, startx=-1, starty=0)
squares, current_block, speed, bottom, line, high_score, running, timer, mod = {}, [], 500, [], [], 0, True, False, []

def square(colour): #fix lag
    global left_x, right_x, down_x, sq, initial, orientation, block
    draw.goto(squares[sq][1], squares[sq][2])
    draw.pendown()
    draw.color(colour)
    draw.fillcolor(colour)
    draw.begin_fill()
    for i in range(4):
        draw.forward(40)
        draw.left(90)
    draw.end_fill()
    draw.penup()
    squares[sq][0] = colour

def initial_block():
    global colours, blocks, orientation, sq, colour, block, start_block, initial, speed
    colours, blocks = ["red", "orange", "yellow", "green", "lightblue", "blue", "purple"], ["I", "J", "L", "O", "S", "Z", "T"]
    start_block = colours[random.randint(0, 6)], blocks[random.randint(0, 6)]
    colour, block, orientation, sq, initial = start_block[0], start_block[1], 0, -5, -5
    draw_block()

def write_score():
    global score, high_score, level
    score_writer.clear()
    score_writer.goto(-180, 300)
    score_writer.write("Level " + str(level), font=("Courier", 10, "bold"), align="left")
    score_writer.goto(0, 280)
    score_writer.write(score, font=("Courier", 28, "bold"), align="center")
    score_writer.goto(180, 300)
    score_writer.write(high_score, font=("Courier", 10, "bold"), align="right")
    if score >= high_score:
        high_score = score
    screen.ontimer(write_score, 200)
    
def draw_block():
    global sq, orientation, colour, block, undo, left_x, right_x, initial, turn, steps, down_x, stop
    draw.clear()
    mod.clear()
    current_block.clear()
    bottom.clear()
    turn, left_x, right_x, down_x, sq, stop = True, 9, 0, -350, initial, False
    draw.penup()
    steps = {
        "I":{ 0:[0, -1, 2, 1], 90:[1, -10, 20, 10], 180:[11, 1, -2, -1], 270:[-10, 10, 10, 10] },
        "J":{ 0:[0, 1, 1, 10], 90:[-9, 10, 10, -1], 180:[0, -10, 11, 1], 270:[-8, -1, 10, 10]},
        "L":{ 0:[0, 1, 1, 8], 90:[1, 10, -20, -1], 180:[0, 1, 1, -10], 270:[-9, 10, 10, 1] },
        "O":{ 0:[0, 1, 10, -1], 90:[0, 1, 10, -1], 180:[0, 1, 10, -1], 270:[0, 1, 10, -1] },
        "S":{ 0:[0, 1, 8, 1], 90:[0, -10, 11, 10], 180:[-1, 1, -10, 1], 270:[-10, 10, 1, 10] },
        "Z":{ 0:[1, -1, 11, 1], 90:[1, -10, 9, 10], 180:[-9, -1, 11, 1], 270:[1, 10, -9, -10] },
        "T":{ 0:[-1, 1, 1, 9], 90:[0, -10, 20, -11], 180:[-1, 1, 1, -11], 270:[0, -10, 20, -9] }
        }
    draw.goto(squares[sq][1], squares[sq][2])
    for i in steps[block][orientation]:
        sq += i
        current_block.append(sq)
        bottom.append(sq)
    for i in current_block:
        if i % 10 == 0:
            mod.append(10)
        else:
            mod.append(i % 10)
    down_x, left_x, right_x, sq = max(current_block), current_block[mod.index(min(mod))], current_block[mod.index(max(mod))], initial
    for i in steps[block][orientation]:
        sq += i
        if sq > 150 or (squares[sq + 10][0] != "black" and (sq + 10) not in bottom):
            stop = True
        squares[sq][0] = colour
    for i in range(160):
        sq = i + 1
        if squares[i + 1][0] != "black":
            square(squares[i + 1][0])
    draw.penup()
    draw.goto(-200, 285)
    draw.pendown()
    draw.color("red")
    draw.goto(200, 285)
    draw.penup()
    sq = initial
    if running:
        line_check()

def down(): 
    global sq, initial, setup, down_x, colour, start_block, speed, stop, running, timer
    if running == True:
        if down_x <= 150 and stop == False:
            colour = "black"
            draw_block()
            sq, initial, colour = sq + 10, initial + 10, start_block[0]
            draw_block()
        else:
            initial_block()
        if timer == False:
            screen.ontimer(down, speed)
    
def turn_left():
    global orientation, running, sq, colour, start_block, initial, turn, steps, block, stop
    if running == True:
        bottom.clear()
        if orientation == 0:
            orientation, stop, turn = 270, False, True
        else:
            orientation, stop, turn = orientation - 90, False, True
        for i in steps[block][orientation]:
            if (sq % 10 == 1 and (sq + i) % 10 == 0) or ((sq + i) % 10 == 1 and sq % 10 == 0) or sq + i < 1 or sq < 1:
                turn, sq = False, sq + i
        if orientation == 270:
            orientation, sq = 0, initial
        else:
            orientation, sq = orientation + 90, initial 
        if turn == True:
            draw.goto(squares[initial][1], squares[initial][2])
            colour = "black"
            draw_block()
            if orientation == 0:
                orientation, sq = 270, initial
            else:
                orientation, sq = orientation - 90, initial
            for i in steps[block][orientation]:
                sq += i
                bottom.append(sq)
                if sq > 150 or (squares[sq + 10][0] != "black" and (sq + 10) not in bottom):
                    stop = True
            sq, colour = initial, start_block[0]
            draw_block()

def turn_right():
    global orientation, running, sq, colour, start_block, initial, turn, steps, block, stop
    if running == True:
        bottom.clear()
        if orientation == 270:
            orientation, stop, turn = 0, False, True
        else:
            orientation, stop, turn = orientation + 90, False, True
        for i in steps[block][orientation]:
            if (sq % 10 == 1 and (sq + i) % 10 == 0) or ((sq + i) % 10 == 1 and sq % 10 == 0) or sq + i < 1 or sq < 1:
                turn, sq = False, sq + i
        if orientation == 0:
            orientation, sq = 270, initial
        else:
            orientation, sq = orientation - 90, initial
        if turn == True:
            draw.goto(squares[initial][1], squares[initial][2])
            colour = "black"
            draw_block()
            if orientation == 270:
                orientation, sq = 0, initial
            else:
                orientation, sq = orientation + 90, initial
            for i in steps[block][orientation]:
                sq += i
                bottom.append(sq)
                if sq > 150 or (squares[sq + 10][0] != "black" and (sq + 10) not in bottom):
                    stop = True
            sq, colour = initial, start_block[0]
            draw_block()

def move_right():
    global undo, sq, colour, start_block, right_x, left_x, initial, stop, running
    if right_x % 10 != 0 and squares[right_x + 1][0] == "black" and running == True:
        draw.penup()
        draw.goto(squares[initial][1], squares[initial][2])
        colour = "black"
        draw_block()
        initial, colour = initial + 1, start_block[0]
        draw.goto(squares[initial][1], squares[initial][2])
        draw_block()

def move_left():
    global undo, sq, colour, start_block, right_x, left_x, initial, stop, running
    if left_x % 10 != 1 and squares[left_x - 1][0] == "black" and running == True:
        draw.penup()
        draw.goto(squares[initial][1], squares[initial][2])
        colour = "black"
        draw_block()
        initial, colour = initial - 1, start_block[0]
        draw.goto(squares[initial][1], squares[initial][2])
        draw_block()

def downward():
    global orientation, running, sq, colour, start_block, initial, turn, steps, block, stop, score
    if running == True:
        stop, colour = False, "black"
        draw_block()
        while sq <= 150 and stop == False:
            sq = initial
            for i in steps[block][orientation]:
                sq += i
                bottom.append(sq)
                if sq > 150 or (squares[sq + 20][0] != "black" and (sq + 20) not in bottom):
                    stop = True
                    break
            if sq <= 150:
                initial, score = initial + 10, score + 2
        sq, colour = initial, start_block[0]
        draw_block()

def line_check():
    global orientation, running, sq, colour, start_block, initial, speed, steps, block, stop, line, squares, level, score, down_x, combo, lines
    line_combos, line3 = [100, 300, 500, 800, 0], 0
    if running == True:
        current = 0
        for y in range(16):
            check = 0
            for x in range(10):
                current += 1
                if squares[current][0] != "black":
                    check += 1
                else:
                    current = (y + 1) * 10
                    break
            if check == 10 and (stop == True or down_x > 150):
                lines, line2, line3, score = lines + 1, True, line3 + 1, score + 50 * combo * level
                line.clear()
                for i in range(current - 10):
                    line.append(squares[i + 1][0])
                for i in range(current - 10):
                    squares[i + 11][0] = line[i]
            else:
                line2 = False
        if stop == True or down_x > 150:
            if line2 == True:
                combo += 1
            else:
                combo = 0
            for i in range(10):
                if squares[i + 1][0] != "black":
                    write_score()
                    game_over()
                    draw_block()
                    break
        score, level = score + line_combos[line3 - 1] * level, int(str((lines + 10) / 10)[0])
        speed = 500 - 40 * level
        if speed < 30:
            speed = 20
            
def game_over():
    global running, timer
    running, timer = False, True

def pause():
    global running, timer
    if running == True:
        running = False
    else:
        running = True
        down()
        
def setup():
    global sq, down_x, score, level, combo, running, lines, speed, timer
    if running == False:
        timer = True
    score_writer.color("white")
    score_writer.penup()
    down_x, score, level, combo, lines, running, speed = -350, 0, 1, 0, 0, True, 500
    draw.clear()
    screen.bgcolor("black")
    draw.penup()
    draw.goto(-200, 365)
    for y in range(20):
        for x in range(10):
            squares[10 * y + x - 19] = ["black", round(draw.xcor()), round(draw.ycor())]
            draw.setx(draw.xcor() + 40)
        draw.goto(-200, draw.ycor() - 40)
    initial_block()
    if timer == True:
        screen.ontimer(down, speed)
        screen.ontimer(line_check, 200)
        screen.ontimer(write_score, 200)
        timer = False

setup()
screen.onkey(setup, "r")
screen.onkey(turn_left, "Down")
screen.onkey(turn_right, "Up")
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")
screen.onkey(downward, "space")
screen.onkey(pause, "d")
if running:
    screen.ontimer(down, speed)
    screen.ontimer(line_check, 200)
    screen.ontimer(write_score, 200)
screen.listen()
turtle.Screen()._root.mainloop(0)
