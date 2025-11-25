from turtle import Turtle
class Snake():
    def __init__(self):
        self.segment = []
        self.create_snake()
        self.head = self.segment[0]

    def create_snake(self): 
        x_col = [(0,0),(-20,0),(-40,0)]
        for x in x_col:
            self.add_segment(x)

    def moves(self):
        for seg in range(len(self.segment)-1,0,-1):
            new_x = self.segment[seg-1].xcor()
            new_y = self.segment[seg-1].ycor()
            self.segment[seg].goto(new_x,new_y)
        self.segment[0].fd(10)
    
    def add_segment(self,position):
            t = Turtle(shape="square")
            t.color("white")
            t.penup()
            t.goto(position)
            self.segment.append(t)
    def extend_segment(self):
         last_seg_po = self.segment[-1].position()
         self.add_segment(last_seg_po)
    # Movement controls
    def up(self):
        if self.head.heading()!=270:  # 270 means down so it's preventing 180 degree turn
                self.head.setheading(90)

    def down(self):
         if self.head.heading()!=90: # 90 means up preventing 180deg turn
              self.head.setheading(270)
    def left(self):
         if self.head.heading()!=0: # 0 means right preventing 180deg turn
              self.head.setheading(180)
    def right(self):
         if self.head.heading()!=180: # 180 means left preventing 180deg turn
              self.head.setheading(0)
    def reset(self):
         for seg in self.segment:
              seg.goto(1000,1000)
         self.segment.clear()
         self.create_snake()
         self.head = self.segment[0]         

              


    

