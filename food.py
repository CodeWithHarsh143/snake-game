from turtle import Turtle
import random as rd

class Food(Turtle):
    def __init__(self, shape = "circle", undobuffersize = 1000, visible = True):
        super().__init__(shape, undobuffersize, visible)
        self.penup()
        self.shapesize(stretch_len=0.5,stretch_wid=0.5) 
        self.color("red")
        self.speed("fastest")
        self.refresh()
        
    def refresh(self):
        self.x_coor = rd.randint(-280,280)
        self.y_coor = rd.randint(-250,250)
        self.goto(self.x_coor,self.y_coor)
    