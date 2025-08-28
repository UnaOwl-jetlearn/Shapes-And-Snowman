import pgzrun
def draw():
    screen.clear()
    screen.fill("lightblue")
    
    #Body
    screen.draw.filled_circle((350,380), 100, color = "white") 
    screen.draw.filled_circle((350,230), 80, color = "white") 
    screen.draw.filled_circle((350,120), 50, color = "white")
    
    #Arms
    screen.draw.line((180,180),(270,220), color = "brown")
    screen.draw.line((550,180),(430,220), color = "brown")
   
   #Face
    screen.draw.filled_circle((325,115), 6, color = "black")
    screen.draw.filled_circle((370,115), 6, color = "black")
    
    screen.draw.filled_circle((350,140), 10, color = "black")


pgzrun.go()