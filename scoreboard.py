from turtle import Turtle



class ScoreBoard(Turtle):
    scoreboard_num = 0
    
    def __init__(self):
        super().__init__()
        if ScoreBoard.scoreboard_num == 0:
            self.goto(-100,220)
        else:
            self.goto(100,220)
        self.score = 0
        self.penup()
        self.hideturtle()
        self.color("white")
        self.write(self.score,align="center",font=("Courier",60,"bold"))
        ScoreBoard.scoreboard_num += 1
        
        
    def increase_score(self):
        self.clear()
        self.score += 1
        self.write(self.score,align="center",font=("Arial",40,"bold"))