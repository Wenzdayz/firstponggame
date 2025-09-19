from turtle import Turtle
import time 
class Ball(Turtle):
    def __init__(self):
        super().__init__()
    
        self.shape("circle")
        self.color("white")
        self.penup()
        
        # self.goto(0,-285) 
        
        self.y = 10
        self.x = 10
        
    # def set_direction(self,angle):
    #     self.setheading(angle)
   
    # def move_left(self):
    #     if self.ycor() > -280:
    #         self.setheading(220)
    #     self.forward(20)
        
    # def move_right(self):
    #     if self.ycor() > -280:
    #         self.setheading(310)
    #     self.forward(20)
    
    def move(self):
        x_cor = self.xcor() + self.x
        y_cor = self.ycor() + self.y
        self.goto(x_cor,y_cor)
        
      
    def bounce_y(self):
        self.y *= -1
    
    def bounce_x(self):
        self.x *= -1 
    
    def reset(self):
        self.goto(0,0)
        self.bounce_x()
    