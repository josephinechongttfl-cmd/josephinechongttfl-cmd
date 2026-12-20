import random, turtle, math, sys
screen, draw = turtle.Screen(), turtle.Turtle()
draw.speed(0)
screen.tracer(0, 0)
draw.hideturtle()
screen.setup(width=550, height=600, startx=0, starty=0)

def square(colour, side_length):
    draw.pendown()
    draw.color("black")
    draw.fillcolor(colour)
    draw.begin_fill()
    for i in range(4):
        draw.forward(side_length)
        draw.left(90)
    draw.end_fill()
    draw.penup()

def goto(x):
    draw.penup()
    draw.goto(squares[x][0], squares[x][1])

def find_coords(x, y):
    global sq
    sq = math.ceil((x + 240) / 40) + (math.ceil((-y + 200) / 40) - 1) * 12
    if squares[sq][2] == 0:
        clear_blanks()
    elif squares[sq][2] != "mine" and squares[sq][2] != 0:
        goto(sq)
        square("#384148", 40)
        draw.goto(squares[sq][0] + 20, squares[sq][1])
        draw.color(colours[squares[sq][2]])
        draw.write(squares[sq][2], align="center", font=("minesweeper", 20, "bold"))
        draw.color("black")
        squares[sq][3] = "checked"
        screen.update()
    else:
        for i in all_mines:
            goto(i)
            square("#384148", 40)
            draw.goto(squares[i][0] + 20, squares[i][1] + 5)
            draw.write("\U0001F4A3", align="center", font=("Courier", 20, "normal"))
        for i in range(144):
            if squares[i + 1][4] == True and i + 1 not in all_mines:
                goto(i + 1)
                square("#883333", 40)
                draw.goto(draw.xcor() + 20, draw.ycor())
                draw.write("\U0001F6A9", align="center", font=("minesweeper", 20, "bold"))
        goto(sq)
        square("#883333", 40)
        draw.goto(squares[sq][0] + 20, squares[sq][1] + 5)
        draw.write("\U0001F4A3", align="center", font=("Courier", 20, "normal"))
        screen.update()
        screen.bgcolor("#883333")
        sys.exit()

def flag(x, y):
    global sq, check, flags_placed
    check, sq = 0, math.ceil((x + 240) / 40) + (math.ceil((-y + 200) / 40) - 1) * 12
    goto(sq)
    if squares[sq][4] == False and squares[sq][3] != "checked" and flags_placed > 0:
        flags_placed -= 1
        all_mines.sort()
        for i in range(144):
            if squares[i + 1][4] == True:
                if i + 1 in all_mines:
                    check += 1
        if check + 1 == mines:
            square("#38FF38", 40)
            draw.goto(draw.xcor() + 20, draw.ycor())
            draw.color("green")
            draw.write("\U0001F6A9", align="center", font=("minesweeper", 20, "bold"))
            screen.bgcolor("#38FF38") 
            sys.exit()
        else:
            square("#384148", 40)
            draw.penup()
            draw.goto(draw.xcor() + 20, draw.ycor())
            draw.color("black")
            draw.write("\U0001F6A9", align="center", font=("minesweeper", 20, "bold"))
            squares[sq][4] = True
    elif squares[sq][3] != "checked" and squares[sq][4] == True:
        flags_placed += 1
        square("#777777", 40)
        squares[sq][4] = False
    sq = 0
    draw.penup()
    draw.goto(-170, 240)
    draw.fillcolor("white")
    draw.begin_fill()
    for i in range(4):
        draw.forward(50)
        draw.left(90)
    draw.end_fill()
    draw.write(flags_placed, font=("minesweeper", 30, "bold"))
    
def check_blanks(s):
    if squares[s][2] == 0 or s - 12 > 0 and squares[s - 12][2] == 0 or s % 12 != 0 and squares[s + 1][2] == 0 or s + 12 < 145 and squares[s + 12][2] == 0:
        return True
    if s % 12 != 1 and squares[s - 1][2] == 0 or s - 13 > 0 and s % 12 != 1 and squares[s - 13][2] == 0 or s - 11 > 0 and s % 12 != 0 and squares[s - 11][2] == 0:
        return True
    if s + 11 < 145 and s % 12 != 1 and squares[s + 11][2] == 0 or s + 13 < 145 and s % 12 != 0 and squares[s + 13][2] == 0:
        return True

def clear_blanks():
    global mine_clicked, sq
    start = sqr = sq
    goto(sq)
    if sq - 12 > 0:
        direction = "up"
    elif sq % 12 != 0:
        direction = "right"
    elif sq + 12 < 145:
        direction = "down"
    elif sq % 12 != 1:
        direction = "left"
    while squares[sq][2] == 0:
        if direction == "up" and sq - 12 > 0:
            sq -= 12
            if sq - 12 < 1:
                sq = start
                direction = "right"
        elif direction == "right" and sq % 12 != 0:
            sq += 1
            if sq % 12 == 0:
                sq = start
                direction = "down"
        elif direction == "right":
            direction = "down"
        elif direction == "down" and sq + 12 < 145:
            sq += 12
            if sq + 12 > 144:
                sq = start
                direction = "left"
        elif direction == "left" and sq % 12 != 1:
            sq -= 1
    start, count = sq, 0
    draw.penup()
    while sq != start or count == 0: #clear blanks 
        count += 1
        if squares[sq][2] == 0:
            goto(sq)
            square("#384148", 40)
            squares[sq][3] = "checked"
            sqr = sq
            if sq < 13 or direction == "down":
                while sq + 12 < 145 and squares[sq][2] == 0:
                    goto(sq)
                    square("#384148", 40)
                    squares[sq][3] = "checked"
                    sq += 12
                sq = sqr
            if sq > 132 or direction == "up":
                while sq - 12 > 0 and squares[sq][2] == 0:
                    goto(sq)
                    square("#384148", 40)
                    squares[sq][3] = "checked"
                    sq -= 12
                sq = sqr
            if sq % 12 == 1:
                while sq < 145 and squares[sq][2] == 0:
                    goto(sq)
                    square("#384148", 40)
                    squares[sq][3] = "checked"
                    sq += 1
                sq = sqr
            if sq % 12 == 0:
                while sq > 0 and squares[sq][2] == 0:
                    goto(sq)
                    square("#384148", 40)
                    squares[sq][3] = "checked"
                    sq -= 1
                sq = sqr
            if direction == "down":
                while sq + 12 < 145 and squares[sq][2] == 0:
                    sqr = sq
                    while squares[sq][2] == 0:
                        goto(sq)
                        square("#384148", 40)
                        squares[sq][3] = "checked"
                        sq -= 1
                    sq = sqr + 12
                    squares[sq][3] = "checked"
                if squares[sq][2] == 0:
                    direction = "left"
            elif direction == "left":
                while sq % 12 != 1 and squares[sq][2] == 0:
                    goto(sq)
                    square("#384148", 40)
                    squares[sq][3] = "checked"
                    sq -= 1
                if squares[sq][2] == 0:
                    direction = "up"
            elif direction == "up":
                while sq - 12 > 0 and squares[sq][2] == 0 and check_blanks(sq) == True:
                    sqr = sq
                    while sq < 145 and squares[sq][2] == 0:
                        goto(sq)
                        square("#384148", 40)
                        squares[sq][3] = "checked"
                        sq += 1
                    sq = sqr - 12
                    squares[sq][3] = "checked"
                if squares[sq][2] == 0:
                    direction = "right"
            elif direction == "right":
                while sq % 12 != 0 and squares[sq][2] == 0 and check_blanks(sq) == True:
                    goto(sq)
                    square("#384148", 40)
                    squares[sq][3] = "checked"
                    sq += 1
                if squares[sq][2] == 0:
                    direction = "down"
        elif direction == "up":
            if sq % 12 == 0 or squares[sq + 1][2] == "mine" or squares[sq + 1][2] == 0 or check_blanks(sq + 1) != True:
                if squares[sq + 12][2] == 0 and sq % 12 == 0:
                    sq += 12
                    direction = "down"
                elif sq - 12 < 1 or squares[sq - 12][2] == "mine" or squares[sq - 12][2] == 0 or check_blanks(sq - 12) != True:
                    if sq % 12 == 1 or squares[sq - 1][2] == "mine" or squares[sq - 1][2] == 0 or check_blanks(sq - 1) != True:
                        sq += 1
                        while squares[sq][2] == 0 and sq % 12 != 0 and check_blanks(sq) == True:
                            goto(sq)
                            square("#384148", 40)
                            squares[sq][3] = "checked"
                            sq += 1
                        direction = "right"
                        if sq % 12 == 0 and check_blanks(sq) == True:
                            while squares[sq][2] == 0 and sq + 12 < 145:
                                goto(sq)
                                square("#384148", 40)
                                squares[sq][3] = "checked"
                                sq += 12
                            direction = "down"
                    else:
                        sq -= 1
                        direction = "left"
                else:
                    sq -= 12
                    direction = "up"
            else:
                sq += 1
                direction = "right"
        elif direction == "right":
            if sq + 12 > 144 or squares[sq + 12][2] == "mine" or squares[sq + 12][2] == 0 or check_blanks(sq + 12) != True:
                if sq + 12 < 145 and squares[sq + 12][2] == 0 and sq % 12 == 0:
                    sq += 12
                    direction = "down"
                elif sq % 12 == 0 or squares[sq + 1][2] == "mine" or squares[sq + 1][2] == 0 or check_blanks(sq + 1) != True:
                    if sq - 12 < 1 or squares[sq - 12][2] == "mine" or squares[sq - 12][2] == 0 or check_blanks(sq - 12) != True:
                        while squares[sq][2] == 0 and sq < 133 and check_blanks(sq) == True: 
                            goto(sq)
                            square("#384148", 40)
                            squares[sq][3] = "checked"
                            sq += 12
                        direction = "down"
                        if sq > 132:
                            while squares[sq][2] == 0 and check_blanks(sq) == True:
                                goto(sq)
                                square("#384148", 40)
                                squares[sq][3] = "checked"
                                sq -= 1
                            direction = "left"
                    else:
                        sq -= 12
                        direction = "up"
                else:
                    sq += 1
                    direction = "right"
            else:
                sq += 12
                direction = "down"
        elif direction == "down":
            if sq % 12 == 1 or squares[sq - 1][2] == "mine" or squares[sq - 1][2] == 0 or check_blanks(sq - 1) != True:
                if squares[sq - 1][2] == 0 and sq > 132 and sq < 145:
                    sq -= 1
                    direction = "left"
                elif sq + 12 > 144 or squares[sq + 12][2] == "mine" or squares[sq + 12][2] == 0 or check_blanks(sq + 12) != True:
                    if sq % 12 == 0 or squares[sq + 1][2] == "mine" or squares[sq + 1][2] == 0 or check_blanks(sq + 1) != True:
                        sq -= 1
                        while squares[sq][2] == 0 and (sq) % 12 != 1 and check_blanks(sq) == True:
                            goto(sq)
                            square("#384148", 40)
                            squares[sq][3] = "checked"
                            sq -= 1
                        direction = "left"
                        if sq % 12 == 1:
                            while squares[sq][2] == 0 and check_blanks(sq) == True:
                                goto(sq)
                                square("#384148", 40)
                                squares[sq][3] = "checked"
                                sq -= 12
                            direction = "up"
                    else:
                        sq += 1
                        direction = "right"
                else:
                    sq += 12
                    direction = "down"
            else:
                sq -= 1
                direction = "left"
        elif direction == "left":
            if sq - 12 < 1 or squares[sq - 12][2] == "mine" or squares[sq - 12][2] == 0 or check_blanks(sq - 12) != True:
                if sq % 12 == 1 or squares[sq - 1][2] == "mine" or squares[sq - 1][2] == 0 or check_blanks(sq - 1) != True:
                    if sq + 12 > 144 or squares[sq + 12][2] == "mine" or squares[sq + 12][2] == 0 or check_blanks(sq + 12) != True:
                        sq -= 12
                        while squares[sq][2] == 0 and (sq) > 12 and check_blanks(sq) == True:
                            goto(sq)
                            square("#384148", 40)
                            squares[sq][3] = "checked"
                            sq -= 12
                        direction = "up"
                        if sq < 13:
                            while squares[sq][2] == 0 and check_blanks(sq) == True:
                                goto(sq)
                                square("#384148", 40)
                                squares[sq][3] = "checked"
                                sq += 1
                            direction = "right"
                    else:
                        sq += 12
                        direction = "down"
                else:
                    sq -= 1
                    direction = "left"
            else:
                sq -= 12
                direction = "up"
        squares[sq][3], squares[sq][5] = "checked", direction
        if squares[sq][2] != 0:
            goto(sq)
            square("#384148", 40)
            draw.goto(squares[sq][0] + 20, squares[sq][1])
            draw.color(colours[squares[sq][2]])
            draw.write(squares[sq][2], align="center", font=("minesweeper", 20, "bold"))
            draw.color("black")
        else:
            goto(sq)
        sqr = sq
        if squares[sq][5] == "up" and sq % 12 > 0 and squares[sq][2] != 0 and squares[sq + 1][2] == 0:
            while squares[sq + 1][2] == 0 and (sq + 1) % 12 > 0:
                goto(sq + 1)
                square("#384148", 40)
                squares[sq][3] = "checked"
                sq += 1
        elif squares[sq][5] == "down" and sq % 12 != 1 and squares[sq - 1][2] == 0 and squares[sq][2] != 0:
            while squares[sq - 1][2] == 0 and (sq - 1) % 12 != 1:
                goto(sq - 1)
                square("#384148", 40)
                squares[sq][3] = "checked"
                sq -= 1
        elif squares[sq][5] == "right" and sq + 12 < 145 and squares[sq + 12][2] == 0 and squares[sq][2] != 0:
            while sq + 12 < 145 and squares[sq + 12][2] == 0:
                goto(sq + 12)
                square("#384148", 40)
                squares[sq][3] = "checked"
                sq += 12
        elif squares[sq][5] == "left" and sq - 12 > 0 and squares[sq - 12][2] == 0 and squares[sq][2] != 0:
            while sq - 12 > 0 and squares[sq - 12][2] == 0:
                goto(sq - 12)
                square("#384148", 40)
                squares[sq][3] = "checked"
                sq -= 12
        sq = sqr
        screen.update()

def remove(r):
    if r in all_squares:
        all_squares.remove(r)
def setup(x, y):
    global mine_clicked, pressed, sq
    mine_clicked, pressed, sq = False, True, math.ceil((x + 240) / 40) + (math.ceil((-y + 200) / 40) - 1) * 12
    all_squares.remove(sq)
    remove(sq - 12)
    remove(sq + 12)
    remove(sq + 1)
    remove(sq - 1)
    if sq - 13 in all_squares and sq % 12 != 1:
        all_squares.remove(sq - 13)
    if sq - 11 in all_squares and sq % 12 != 0:
        all_squares.remove(sq - 11)
    if sq + 11 in all_squares and sq % 12 != 1:
        all_squares.remove(sq + 11)
    if sq + 13 in all_squares and sq % 12 != 0:
        all_squares.remove(sq + 13)
    for i in range(mines):
        chosen = random.randint(0, 134 - i)
        squares[all_squares[chosen]][2] = "mine"
        all_mines.append(all_squares[chosen])
        del all_squares[chosen]
    for i in range(mines):
        if all_mines[i] - 12 > 0 and all_mines[i] - 12 < 145: #top
            if squares[all_mines[i] - 12][2] != "mine":
                squares[all_mines[i] - 12][2] += 1
        if all_mines[i] - 11 > 0 and all_mines[i] - 11 < 145 and all_mines[i] % 12 != 0: #top right
            if squares[all_mines[i] - 11][2] != "mine":
                squares[all_mines[i] - 11][2] += 1
        if all_mines[i] + 1 > 0 and all_mines[i] + 1 < 145 and all_mines[i] % 12 != 0: #right
            if squares[all_mines[i] + 1][2] != "mine":
                squares[all_mines[i] + 1][2] += 1
        if all_mines[i] + 13 > 0 and all_mines[i] + 13 < 145 and all_mines[i] % 12 != 0: #bottom right
            if squares[all_mines[i] + 13][2] != "mine":
                squares[all_mines[i] + 13][2] += 1
        if all_mines[i] + 12 > 0 and all_mines[i] + 12 < 145: #bottom
            if squares[all_mines[i] + 12][2] != "mine":
                squares[all_mines[i] + 12][2] += 1
        if all_mines[i] + 11 > 0 and all_mines[i] + 11 < 145 and all_mines[i] % 12 != 1: #bottom left
            if squares[all_mines[i] + 11][2] != "mine":
                squares[all_mines[i] + 11][2] += 1
        if all_mines[i] - 1 > 0 and all_mines[i] - 1 < 145 and all_mines[i] % 12 != 1: #left
            if squares[all_mines[i] - 1][2] != "mine":
                squares[all_mines[i] - 1][2] += 1
        if all_mines[i] - 13 > 0 and all_mines[i] - 13 < 145 and all_mines[i] % 12 != 1: #top left
            if squares[all_mines[i] - 13][2] != "mine":
                squares[all_mines[i] - 13][2] += 1
    screen.update()
    clear_blanks()
    screen.onscreenclick(find_coords, 1)
    screen.onscreenclick(flag, 3)
    
squares, count, mines, all_squares, all_mines, pressed, flags_placed = {}, 0, 22, [], [], False, 22
colours = {1:"#58809F", 2:"#5FAF61", 3:"#E46F7F", 4:"#E685F7", 5:"#C99D26", 6:"#539396", 7:"#8D8E8F", 8:"black"}
#square number:[x coord, y coord, mine/number, checked, flagged, direction]

draw.penup()
draw.goto(-240, 160)
for i in range(12):
    for i in range(12):
        count += 1
        squares[count] = [round(draw.xcor()), round(draw.ycor()), 0, "", False, ""]
        square("#777777", 40)
        draw.goto(round(draw.xcor() + 40), round(draw.ycor()))
        all_squares.append(count)
    draw.penup()
    draw.goto(-240, draw.ycor() - 40)
draw.penup()
draw.goto(-200, 250)
draw.write("\U0001F6A9", align="center", font=("minesweeper", 30, "bold"))
draw.penup()
draw.goto(-170, 240)
draw.write(flags_placed, font=("minesweeper", 30, "bold"))
if pressed == False:
    screen.onscreenclick(setup)
turtle.done()
