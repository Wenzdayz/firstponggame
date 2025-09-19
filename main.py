from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
import time 
from scoreboard import ScoreBoard

screen= Screen()
screen.setup(width= 800, height= 600)
screen.bgcolor("black")
screen.listen()
screen.tracer(0)


t = Turtle()
t.color("white")
t.pensize(5)
t.penup()
t.goto(0,300)
t.setheading(270)
t.hideturtle()


for _ in range(int(screen.window_height()/30)):
    t.pendown()
    t.forward(15)
    t.penup()
    t.forward(15)
    
paddle_1 = Paddle()
paddle_2 = Paddle()

ball = Ball()

scoreboard_1 = ScoreBoard()
scoreboard_2 = ScoreBoard()
screen.onkey(paddle_1.up,"Up")
screen.onkey(paddle_1.down,"Down")
screen.onkey(paddle_2.up,"A")
screen.onkey(paddle_2.down,"S")



    
game_is_on = True

# # abt_togo_left = False
# # abt_togo_right = False
# comeback = False
# just_went_left = False


while game_is_on:
    screen.update()
    time.sleep(0.2)
    
    if ball.ycor() > 280 or ball.ycor() < -280 :
        ball.bounce_y()
    elif ball.distance(paddle_2.paddles[0]) < 20 or ball.distance(paddle_2.paddles[1]) < 20 or ball.distance(paddle_2.paddles[1]) < 20:
        ball.bounce_x()
    elif ball.distance(paddle_1.paddles[0]) < 20 or ball.distance(paddle_1.paddles[1]) < 20 or ball.distance(paddle_1.paddles[1]) < 20:
        ball.bounce_x()
    elif ball.xcor() > 380  :
        scoreboard_1.increase_score()
        ball.reset()
    elif ball.xcor() < -380:
        scoreboard_2.increase_score()
        ball.reset()
    ball.move()  
    
print(screen.window_width())  
screen.exitonclick()