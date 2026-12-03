from p5 import *
from random import randint 
chrono=None
def setup():
    global clockpng,flagpng40,flagpng45,minepng
    global color,etats,nombres
    global vertclair,vertfoncer,marronclair,marronfoncer
    global flag,flagcount,minespawn,facile,normal,dificile,loose,chrono
    global bl,ac 

    size(450,420)

    clockpng=load_image("https://www.google.com/logos/fnbx/minesweeper/clock_icon.png")
    flagpng40=load_image("https://raw.githubusercontent.com/Mnfinity/minesweeper/bba3f323026bdd65ef96664bd9aecad3aef01265/flag_icon.png")
    flagpng45=load_image("https://raw.githubusercontent.com/Mnfinity/minesweeper/bba3f323026bdd65ef96664bd9aecad3aef01265/flag_icon.png")
    minepng=load_image("https://external-content.duckduckgo.com/iu/?u=http%3A%2F%2Fwww.rw-designer.com%2Ficon-image%2F3078-256x256x32.png&f=1&nofb=1&ipt=67a7076b9be09cfaa19c27c5990e41a4f8eaaf4bf8fc96a9d1e1f3584b57fc5f&ipo=images")
    
    #contre bug de la lib pc
    police = create_font("arial.ttf", 20)
    text_font(police)

    #couleur des case
    color=[[0,0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0,0]]
            
            
    #couleur
    vertclair=170, 215, 81
    vertfoncer=162, 209, 73
    marronclair=229, 194, 159
    marronfoncer=215, 184, 153   
    
    #mines
    etats=[[0,0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0,0]]    

    #nombres
    nombres=[[0,0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0,0]] 
    
    #flag                
    flag=[[0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0]]            

    #mode/flag
    flagcount=0
    minespawn=0
    facile=1
    normal=2
    dificile=3


    mod=facile
    if mod==1:
        flagcount=10
        minespawn=10
    if mod==2:
        flagcount=40
        minespawn=40
    if mod==3:
        flagcount=99
        minespawn=99
    
    
    #mine
    loose=0
    a=0
    b=0
    bl=b-1
    ac=a-1
    
    while minespawn>0:
     
        a=randint(0,9)
        b=randint(0,7)
        bl=b-1
        ac=a-1
        minespawn=minespawn-1
        if etats[b][a]==1:
            minespawn=minespawn+1
        else:    
            etats[b][a]=1
        
            for l in range (3):
                for c in range (3):
                    
                    if ac< 0 or ac>9 :
                        pass
                    elif bl<0 or bl>7 :
                        pass
                    else:
                        nombres[bl][ac]=nombres[bl][ac]+1
                    ac=ac+1
                ac=a-1 
                bl=bl+1 
            
            
    #verif mine
    for l2 in range (8):
        for c2 in range (10):
            if etats[l2][c2]==1 and nombres[l2][c2]>=1:
                nombres[l2][c2]=0
            
            
            
    print(nombres)  
    
    
    

def draw():
    
    global caseX,caseY,case1,case2
    
    background(87, 138, 52)
    circle(mouse_x, mouse_y, 1)
    line(0,60,450,60)
    noStroke()
    
    scaleX=width/450
    scaleY=height/420
    scale(min(scaleX,scaleY))
    souris=(min(scaleX,scaleY))
    
    #icone 
    image(clockpng,227.5,10,40,40)
    image(flagpng40,137.5,10,40,40)
         
    #flag
    text_size(30)
    fill(0,0,0)
    text(str(flagcount),182.5,15)
    
    #bouton dificulter
    fill(255,255,255)
    rect(15,15,67.5,30)
    text_size(15)
    fill(0,0,0)
    text("facile",32,21)
  
    
    #chrono
    if chrono != None:
        seconde=(millis()-chrono)//1000%60
        minute=(millis()-chrono)//1000//60     
 
        secondetext=str(seconde)  
        
        if seconde<10:
            secondetext="0"+str(seconde)
        
        text_size(30)
        fill(0,0,0)
        text(str(minute)+":"+str(secondetext),272.5,15)
    elif chrono == None:
        text_size(30)
        fill(0,0,0)
        text("0"+":"+"00",272.5,15)        
    
 
    #plateau   
    x1=-45
    x2=-90
    y=60
    
    for l in range(8):
        for c in range(5):
 
            x1=x1+90
            x2=x2+90
             
            if color[l][x1//45]==1:
                fill(*marronclair)
                rect(x1,y,45,45) 
                
            else:  
                fill(*vertclair)
                rect(x1,y,45,45)
                
            if color[l][x2//45]==1:
                fill(*marronfoncer)
                rect(x2,y,45,45)
    
            else:
                fill(*vertfoncer)
                rect(x2,y,45,45)
            
        if x1 > x2:
            x1 = -90
            x2 = -45
        else:
            x1 = -45
            x2 = -90
          
        y=y+45
        
     
    #valeur case
    mousey=mouse_y/souris-60  
    
    case1=mouse_x/souris//45
    case2=mousey//45
    
    caseX=case1*45
    caseY=case2*45+60
            
              
    #surlignement au survol
    if case2>=0:
        fill(220,220,220,120)
        rect(caseX,caseY,45,45)
    
    #flag,mine et nombres sur le damier
    y=60
    for l1 in range(8):
        for c1 in range(5):
 
            x1=x1+90
            x2=x2+90
      
            if etats[l1][x1//45]==1 and color[l1][x1//45]==1:
                image(minepng,x1,y,45,45)
                
            if etats[l1][x2//45]==1 and color[l1][x2//45]==1:
                image(minepng,x2,y,45,45)  
                
            if nombres[l1][x1//45]>=1 and color[l1][x1//45]==1:
                text_size(30)
                fill(0,0,0)
                text(str(nombres[l1][x1//45]),x1,y)
                
            if nombres[l1][x2//45]>=1 and color[l1][x2//45]==1:
                text_size(30)
                fill(0,0,0)
                text(str(nombres[l1][x2//45]),x2,y)
            
            if flag[l1][x1//45]==1 :
                image(flagpng45,x1,y,45,45)
                
            if flag[l1][x2//45]==1 :
                image(flagpng45,x2,y,45,45)           
            
        if x1 > x2:
            x1 = -90
            x2 = -45
        else:
            x1 = -45
            x2 = -90
          
        y=y+45    
    
def mouse_pressed():
    global flag,flagcount,chrono  
    
    #recoloration/recoloration des voisin
    verifier=[case2,case1]
     
    if mouse_button=="LEFT" and flag[int(case2)][int(case1)]==0:
        if chrono==None:
            chrono=millis()
   
        if etats[int(case2)][int(case1)]==1:
            color[int(case2)][int(case1)]=1
        elif nombres[int(case2)][int(case1)]>0:
            color[int(case2)][int(case1)]=1    
        elif etats[int(case2)][int(case1)]==0 and nombres[int(case2)][int(case1)]==0:   
                while len(verifier)>1: 
                    verifier1=verifier.pop(0)
                    verifier2=verifier.pop(0)  
                    
                    for l in range (3):
                            for c in range (3):                    
                                    
                                if 0<= verifier1<=7 and 0<=verifier2<=9 and nombres[int(verifier1)][int(verifier2)]==0 and etats[int(verifier1)][int(verifier2)]==0:
                                    if color[int(verifier1)][int(verifier2)]==0:
                                        verifier.append(verifier1-1)
                                        verifier.append(verifier2-1)
                                        color[int(verifier1)][int(verifier2)]=1
                                    
                                elif 0<= verifier1<=7  and 0<=verifier2<=9 and nombres[int(verifier1)][int(verifier2)]>=1 and etats[int(verifier1)][int(verifier2)]==0:
                                    color[int(verifier1)][int(verifier2)]=1

                                         
                                verifier2=verifier2+1
                            verifier2=verifier2-3 
                            verifier1=verifier1+1  
  
    #possage de flag
                                                                                                                     
    if mouse_button=="RIGHT":
        if color[int(case2)][int(case1)]==1:
            pass
        else:    
            if flag[int(case2)][int(case1)]==0 and color[int(case2)][int(case1)]==0:
                flag[int(case2)][int(case1)]=1
                flagcount=flagcount-1
            elif flag[int(case2)][int(case1)]==1:
                flag[int(case2)][int(case1)]=0
                flagcount=flagcount+1        
        
run()