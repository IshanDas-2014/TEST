import pgzrun
WIDTH=300
HEIGHT=300

def draw():

    W=WIDTH-200
    H=HEIGHT-200
    for i in range(20):

        rect=Rect((0,0),(W,H))
        rect.center=150,150
        screen.draw.rect(rect,(200,0,0))
        W=W-10
        H=H+10


pgzrun.go()