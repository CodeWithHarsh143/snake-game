from turtle import Screen
from snake import Snake
from food import Food
from scorecard import Score
import time

# Set up the screen

screen = Screen()

screen.setup(width=600,height=600)

screen.bgcolor("black")

screen.title("Snake Game")

screen.listen() # help to control the snake

screen.tracer(0)

# making still snake

s = Snake()
food = Food()
score = Score()

# Controlling the snake from keyboard
screen.onkey(s.up,"w")
screen.onkey(s.down,"s")
screen.onkey(s.left,"a")
screen.onkey(s.right,"d")

# Moving Snake on there own

game_is_on = True

while game_is_on:
    screen.update()
    time.sleep(0.1)
    s.moves()

    # distance from the food( collison from the food )
    if s.head.distance(food)<15:
        food.refresh()
        score.Increase()
        s.extend_segment()
    # snake collision with Wall
    if s.head.xcor()>280 or s.head.xcor() <-280 or  s.head.ycor()> 280 or  s.head.ycor()< -280:
       score.reset()
       s.reset()

    # Detecting collision with Snake tail
    for seg in s.segment[1:]:
        if s.head.distance(seg)<10:
            score.reset()
            s.reset()


screen.exitonclick()
