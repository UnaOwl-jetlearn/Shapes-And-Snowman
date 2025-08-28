import pgzrun
def draw():
    screen.clear()
    screen.fill("lightblue")
    screen.draw.line((50,50),(300,300),color = "yellow")
    screen.draw.circle((400,400), 100, color = "purple")
    screen.draw.filled_circle((700,200), 70, color = "red")
    screen.draw.rect(Rect((500,250),(40,90)), color = "blue")
    
    rect2 = Rect((50,100),(100,100))
    screen.draw.filled_rect(rect2, color = "green")


    screen.draw.line((200,80),(300,100), color = "orange")
    screen.draw.line((300,100),(200,100,), color = "orange")
    screen.draw.line((200,100),(200,80), color = "orange")

pgzrun.go()