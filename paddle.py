from turtle import Turtle

FIRST_PADDLE_POSITIONS = [(-380,20),(-380,0),(-380,-20)]
SECOND_PADDLE_POSITIONS = [(380,20),(380,0),(380,-20)]  

class Paddle:
    
    paddle_num = 0 
    
    def __init__(self):
        if Paddle.paddle_num == 0:
            self.paddle_positions =  FIRST_PADDLE_POSITIONS      
        else:
            self.paddle_positions = SECOND_PADDLE_POSITIONS
            
        self.paddles = [Turtle("square") for _ in range(3)]
        
        for paddle_index in range(len(self.paddles)):
            self.paddles[paddle_index].color("white")
            self.paddles[paddle_index].penup()
            self.paddles[paddle_index].goto(self.paddle_positions[paddle_index])
        Paddle.paddle_num += 1
        
        
    def move_paddles(self):
        for paddle_num in range(len(self.paddles) -1 , 0, -1):
            previous_x = self.paddles[paddle_num - 1].xcor()
            previous_y = self.paddles[paddle_num - 1].ycor()   
            self.paddles[paddle_num].goto(previous_x,previous_y)
        self.paddles[0].forward(20)
        
    def up(self):
        self.paddles[0].setheading(90)
        self.move_paddles()
    def down(self):
        self.paddles[0].setheading(270)
        self.move_paddles()
        