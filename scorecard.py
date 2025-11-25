from turtle import Turtle

class Score(Turtle):
    def __init__(self):
        super().__init__(visible=False)
        self.score = 0
        self.penup()
        self.color("white")
        self.highScore = self.read_high_score()
        self.update_score()
    
    def read_high_score(self):
        try:
            with open("data.txt") as file1:
                return int(file1.read())
        except FileNotFoundError:
            with open("data.txt","w") as file1:
                file1.write("0")
            return 0
    
    def update_score(self):
        self.clear()
        self.goto(0,250)
        self.write(f"Score: {self.score} High Score: {self.highScore}",align="center",font=("Arial", 18, "bold"))

    def Increase(self):
        self.score+=1
        self.update_score()
    def reset(self):
        if self.highScore<self.score:
            self.highScore = self.score
            with open("data.txt", "w") as file:
                file.write(str(self.highScore))
        self.score = 0
        self.update_score()

    
