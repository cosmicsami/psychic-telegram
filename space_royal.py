import pygame,pyautogui,time,random
from pygame.locals import *
pygame.font.init()
pygame.mixer.init()
WIDTH,HEIGHT=pyautogui.size()
pl1_h=5
pl2_h=5
space=pygame.display.set_mode((WIDTH,HEIGHT))
sw,sh=WIDTH//20,HEIGHT//10
sw2,sh2=WIDTH//20,HEIGHT//10
ys=pygame.transform.rotate(pygame.transform.scale(pygame.image.load("1.png"),(sw,sh)),-90)
rs=pygame.transform.rotate(pygame.transform.scale(pygame.image.load("2.png"),(sw2,sh2)),-90)
bg=pygame.transform.scale(pygame.image.load("space 2.png"),(WIDTH,HEIGHT))
border=pygame.Rect(WIDTH/2-10,0,20,HEIGHT)
heart=pygame.transform.scale(pygame.image.load("health.png"),(130,130))

def pl1_go(keypress,pl_1):
    if keypress[pygame.K_w]and pl_1.y>0:
        pl_1.y-=10
    if keypress[pygame.K_a]and pl_1.x>0:
        pl_1.x-=10
    if keypress[pygame.K_s]and pl_1.y<HEIGHT-pl_1.height:
        pl_1.y+=10
    if keypress[pygame.K_d]and pl_1.x<border.x-pl_1.width:
        pl_1.x+=10
                
def pl2_go(keypress,pl_2):
    if keypress[pygame.K_UP]and pl_2.y>0:
        pl_2.y-=10
    if keypress[pygame.K_LEFT]and pl_2.x>border.x+border.width:
        pl_2.x-=10
    if keypress[pygame.K_DOWN]and pl_2.y<HEIGHT-pl_2.height:
        pl_2.y+=10
    if keypress[pygame.K_RIGHT]and pl_2.x<WIDTH-pl_2.width:
        pl_2.x+=10        

def handlebullets(pl_1,bullet1,pl_2,bullet2):
    global pl1_h,pl2_h
    for i in bullet1:
        i.x+=30
        if i.x>WIDTH:
            bullet1.remove(i)
        if i.colliderect(pl_2):
            bullet1.remove(i)
            pl2_h=pl2_h-1    
    for i in bullet2:
        i.x-=30
        if i.x<0:
            bullet2.remove(i)
        if i.colliderect(pl_1):
            bullet2.remove(i)
            pl1_h=pl1_h-1       
def draw(pl_1,pl_2,bullet1,bullet2) :
    space.blit(bg,(0,0))
    space.blit(ys,(pl_1.x,pl_1.y))
    space.blit(rs,(pl_2.x,pl_2.y))
    pygame.draw.rect(space,"blue",border)
    for i in bullet1:
        pygame.draw.rect(space,"red",i)
    for s in bullet2:
        pygame.draw.rect(space,"red",s)
    x=150
    x2=WIDTH-150
    for i in range (pl1_h):
        space.blit(heart,(x,10)) 
        x=x+50
    for i in range (pl2_h):
        space.blit(heart,(x2,10)) 
        x2=x2-50
    pygame.display.update()


def main():
    pl_1=pygame.Rect(50,HEIGHT/2,sw,sh)
    pl_2=pygame.Rect(WIDTH-100,HEIGHT/2,sw,sh)
    bullet1=[]
    bullet2=[]
    while 1 :
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_e:
                    bullet=pygame.Rect(pl_1.x+pl_1.width/2,pl_1.y+pl_1.height/2,10,5)
                    bullet1.append(bullet)
                if event.key==pygame.K_RSHIFT:

                    bullet=pygame.Rect(pl_2.x+pl_2.width/2,pl_2.y+pl_2.height/2,10,5)
                    bullet2.append(bullet)
        

        draw(pl_1,pl_2,bullet1,bullet2)
        keypress=pygame.key.get_pressed()
        pl1_go(keypress,pl_1)
        handlebullets(pl_1,bullet1,pl_2,bullet2)
        pl2_go(keypress,pl_2)

        if pl1_h  <= 0:
            exp=pygame.transform.scale(pygame.image.load("exp.png"),(sw,sh))
            space.blit(exp,(pl_1.x,pl_1.y))
            font=pygame.font.SysFont("STHupo",125)
            text=font.render("player two wins!",True,"white")
            space.blit(text,(WIDTH//2-250,HEIGHT//2))
            pygame.display.update()
            pygame.time.delay(5000)
            break
main()
#makeing health bar