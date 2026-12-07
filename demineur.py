from p5 import *
from random import randint 
chrono=None
taille=1
#mode/flag
flagcount=0
minespawn=0 
mod=1
zoom=1
def tableau():
    global color,etats,flag,nombres,mod,x,y,minespawn,flagcount,zoom,chrono   
    

    
    #mod
 
    if mod==1:
        flagcount=10
        minespawn=10
        x=10
        y=8
        zoom=1
        chrono=None
    if mod==2:
        flagcount=40
        minespawn=40
        x=20
        y=16
        zoom=0.5
        chrono=None
    if mod==3:
        flagcount=99
        minespawn=99
        x=30
        y=24
        zoom=1/3
        chrono=None

    
        
            
    #couleur des case
    color=[[0]*x for i in range (y)]    
    
    #mines
    etats=[[0]*x for i in range (y)]    

    #nombres
    nombres=[[0]*x for i in range (y)]
    
    #flag                
    flag=[[0]*x for i in range (y)]
    spawn()
    
def spawn():                                                                  
    global bl,ac       
    global minespawn,loose,chrono,open        
    #mine
    loose=0
    a=0
    b=0
    bl=b-1
    ac=a-1            
    while minespawn>0:
     
        a=randint(0,int(x-1))
        b=randint(0,int(y-1))
        bl=b-1
        ac=a-1
        minespawn=minespawn-1
        if etats[b][a]==1:
            minespawn=minespawn+1
        else:    
            etats[b][a]=1
        
            for l in range (3):
                for c in range (3):                      
                    
                    if ac< 0 or ac>x-1 :
                        pass
                    elif bl<0 or bl>y-1 :
                        pass
                    else:
                        nombres[bl][ac]=nombres[bl][ac]+1
                    ac=ac+1
                ac=a-1 
                bl=bl+1 
            
            
    #verif mine
    for l2 in range (y):
        for c2 in range (x):
            if etats[l2][c2]==1 and nombres[l2][c2]>=1:
                nombres[l2][c2]=0
            
    open=0       
            
                     
                            
                
def setup():
    global clockpng,flagpng40,flagpng45,minepng
    global vertclair,vertfoncer,marronclair,marronfoncer 

    size(450,420)

    clockpng=load_image("https://www.google.com/logos/fnbx/minesweeper/clock_icon.png")
    flagpng40=load_image("https://raw.githubusercontent.com/Mnfinity/minesweeper/bba3f323026bdd65ef96664bd9aecad3aef01265/flag_icon.png")
    flagpng45=load_image("https://raw.githubusercontent.com/Mnfinity/minesweeper/bba3f323026bdd65ef96664bd9aecad3aef01265/flag_icon.png")
    minepng=load_image("https://external-content.duckduckgo.com/iu/?u=http%3A%2F%2Fwww.rw-designer.com%2Ficon-image%2F3078-256x256x32.png&f=1&nofb=1&ipt=67a7076b9be09cfaa19c27c5990e41a4f8eaaf4bf8fc96a9d1e1f3584b57fc5f&ipo=images")
    
                                                                                         
    
    #start les tableaux
    tableau()
    
                                  
    #contre bug de la lib pc
    police = create_font("arial.ttf", 20)
    text_font(police)

            
    #couleur
    vertclair=170, 215, 81
    vertfoncer=162, 209, 73
    marronclair=229, 194, 159
    marronfoncer=215, 184, 153   

        

def draw():
    

    global caseX,caseY,case1,case2,souris,x,y,taille
    
    background(87, 138, 52)
    
    line(0,60,450,60)
    noStroke()
    

    scaleX=width/450
    scaleY=height/420
    scale(min(scaleX,scaleY))
    taille=min(scaleX,scaleY)
    souris=(min(scaleX,scaleY))
    
        
    #icone 
    image(clockpng,227.5,10,int(40/souris),int(40/souris))
    image(flagpng40,137.5,10,int(40/souris),int(40/souris))
         
    #flag
    text_size(30/souris)
    fill(0,0,0)
    text(str(flagcount),182.5,15)
    
 
    #chrono
    if chrono != None:
        seconde=(millis()-chrono)//1000%60
        minute=(millis()-chrono)//1000//60     
 
        secondetext=str(seconde)  
        
        if seconde<10:
            secondetext="0"+str(seconde)
        
        text_size(30/souris)
        fill(0,0,0)
        text(str(minute)+":"+str(secondetext),272.5,15)
    elif chrono == None:
        text_size(30/souris)
        fill(0,0,0)
        text("0"+":"+"00",272.5,15)      
        
    #scale ui mod
    push()     
    if mod==1:
        pass
    if mod==2:
        scale(zoom)
    if mod==3:
        scale(zoom) 
        
 
    #plateau   
    x1=-45
    x2=-90
    y1=60/zoom
    
    for l in range(y):
        for c in range(int(x/2)):
 
            x1=x1+90
            x2=x2+90
             
            if color[l][x1//45]==1:
                fill(*marronclair)
                rect(x1,y1,45,45) 
                
            else:  
                fill(*vertclair)
                rect(x1,y1,45,45)
                
            if color[l][x2//45]==1:
                fill(*marronfoncer)
                rect(x2,y1,45,45)
    
            else:
                fill(*vertfoncer)
                rect(x2,y1,45,45)
            
        if x1 > x2:
            x1 = -90
            x2 = -45
        else:
            x1 = -45
            x2 = -90
          
        y1=y1+45
        
     
    #valeur case
    mousey=mouse_y/souris-60  
    
    case1=mouse_x/souris//(45*zoom)
    case2=mousey//(45*zoom)
    
    caseX=case1*45
    caseY=case2*45+(60/zoom)
            
              
    #surlignement au survol
    if case2>=0:
        fill(220,220,220,120)
        rect(caseX,caseY,45,45)
    
    #flag,mine et nombres sur le damier
    y1=60/zoom
    for l1 in range(y):
        for c1 in range(int(x/2)):
 
            x1=x1+90
            x2=x2+90
      
            if etats[l1][x1//45]==1 and color[l1][x1//45]==1:
                image(minepng,x1,y1,45,45)
                
            if etats[l1][x2//45]==1 and color[l1][x2//45]==1:
                image(minepng,x2,y1,45,45)  
                
            if nombres[l1][x1//45]>=1 and color[l1][x1//45]==1:
                text_size(30)
                fill(0,0,0)
                text(str(nombres[l1][x1//45]),x1,y1)
                
            if nombres[l1][x2//45]>=1 and color[l1][x2//45]==1:
                text_size(30)
                fill(0,0,0)
                text(str(nombres[l1][x2//45]),x2,y1)
            
            if flag[l1][x1//45]==1 :
                image(flagpng45,x1,y1,45,45)
                
            if flag[l1][x2//45]==1 :
                image(flagpng45,x2,y1,45,45)           
            
        if x1 > x2:
            x1 = -90
            x2 = -45
        else:
            x1 = -45
            x2 = -90
          
        y1=y1+45

    #bouton dificulter
    pop()
    fill(255,255,255)
    rect(15,15,67.5/souris,30/souris)
    text_size(15/souris)
    fill(0,0,0)
    if mod==1:
        text_size(15/souris)
        text("facile",32,21)
    elif mod==2: 
        text_size(15/souris)       
        text("normal",32,21)
    else:  
        text_size(15/souris)
        text("dificile",32,21)
        
    if open==1:
        fill(255,255,255)
        rect(15,46,90/souris,90/souris)
        text_size(15)
    
        fill(0,0,0)
        text("facile",42,52)
    
        fill(0,0,0)
        text("normal",42,82)
    
        fill(0,0,0)
        text("dificile",42,112)    
    else: 
        pass  
        
    
def mouse_pressed():
    global flag,flagcount,chrono,mod,open  
    
    #recoloration/recoloration des voisin
    verifier=[case2,case1]
     
    if mouse_button=="LEFT" and flag[int(case2)][int(case1)]==0 and case2>=0:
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
                                    
                                if 0<= verifier1<=y-1 and 0<=verifier2<=x-1 and nombres[int(verifier1)][int(verifier2)]==0 and etats[int(verifier1)][int(verifier2)]==0:
                                    if color[int(verifier1)][int(verifier2)]==0:
                                        verifier.append(verifier1-1)
                                        verifier.append(verifier2-1)
                                        color[int(verifier1)][int(verifier2)]=1
                                    
                                elif 0<= verifier1<=y-1  and 0<=verifier2<=x-1 and nombres[int(verifier1)][int(verifier2)]>=1 and etats[int(verifier1)][int(verifier2)]==0:
                                    color[int(verifier1)][int(verifier2)]=1

                                         
                                verifier2=verifier2+1
                            verifier2=verifier2-3 
                            verifier1=verifier1+1  
  
    #possage de flag
                                                                                                                     
    if mouse_button=="RIGHT" and case2>=0:
        if color[int(case2)][int(case1)]==1:
            pass
        else:    
            if flag[int(case2)][int(case1)]==0 and color[int(case2)][int(case1)]==0:
                flag[int(case2)][int(case1)]=1
                flagcount=flagcount-1
            elif flag[int(case2)][int(case1)]==1:
                flag[int(case2)][int(case1)]=0
                flagcount=flagcount+1        
   
    #choix de dificulter    
    
    if mouse_button=="LEFT" and 15<=mouse_x/souris<=82.5 and 15<=mouse_y/souris<=45:
        if open==0:
            open=1
        else:
            open=0
    if mouse_button=="LEFT" and 15<=mouse_x/souris<=135 and 46<=mouse_y/souris<=76 and open==1:
        mod=1
        tableau()                                                                             
    if mouse_button=="LEFT" and 15<=mouse_x/souris<=135 and 76<=mouse_y/souris<=106 and open==1:
        mod=2
        tableau()
    if mouse_button=="LEFT" and 15<=mouse_x/souris<=135 and 106<=mouse_y/souris<=136 and open==1:
        mod=3
        tableau()    
    else:
        pass
    
        
run()