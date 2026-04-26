import pygame,sys
from pygame.locals import *
import random
pygame.init()
FramesPerSec=pygame.time.Clock()
DISPLAYSURF=pygame.display.set_mode((1920,1080))
DISPLAYSURF.fill((0,0,0))
class clone(pygame.sprite.Sprite):
    y=0
    num=pygame.K_j
    state=1
    dir=1
    def __init__(self,r,numb,dirr):
        super().__init__()
        self.image=pygame.image.load("gargield1.png")
        self.image=pygame.transform.scale(self.image,(50,100))
        self.image=pygame.transform.rotate(self.image,90)
        self.rect=(random.randint(100,600),random.randint(100,600))
        self.y=r
        self.num=numb
        self.dir=dirr
    def move(self):

        self.state=(self.state+self.dir)%4+1
        self.image=pygame.image.load("gargield"+str(self.state)+".png")
        self.rect=(self.rect[0]+self.y,self.rect[1])
        if(self.rect[0]>1920):
            self.rect=(30,self.rect[1])
    def draw(self, surface):
        surface.blit(self.image, self.rect)
    def is_clicked(self,event):
            if event.type==pygame.MOUSEBUTTONDOWN:
                if(event.pos[0]>self.rect[0] and event.pos[0]<self.rect[0]+100):
                    if(event.pos[1]>self.rect[1] and event.pos[1]<self.rect[1]+50):
                        return True
            return False
goon=clone(10,pygame.K_0,1)
boon=clone(10,pygame.K_1,1)
soon=clone(10,pygame.K_2,1)
doon=clone(10,pygame.K_3,1)
imposter=clone(10,pygame.K_4,-1)
listt=[goon,boon,soon,doon,imposter]
font=pygame.font.SysFont("Arial",16)
text_one=font.render("Press space to quit",True, (255,255,255))
font=pygame.font.SysFont("Arial",16)
text_two=font.render("Press k to remove one fake clone. Will affect your score.",True,(255,255,255))
ended=False
font=pygame.font.SysFont("Arial",36)
text_lose=font.render("You guessed incorrectly, try again!",True,(255,255,255))
text_int=font.render("Click the clone that is different to win!",True,(255,255,255))
count=0
while True:
    for event in pygame.event.get():
        for c in listt:
            if(c.is_clicked(event)):
                ended=True
                if(c.dir==1):
                    DISPLAYSURF.fill((0,0,0))
                    DISPLAYSURF.blit(text_lose,(300,300))
                if(c.dir==-1):
                    DISPLAYSURF.fill((0,0,0))
                    text_win=font.render("You guessed correctly, congrats!",True,(255,255,255))
                    text_win_two=font.render("Score="+str(len(listt)),True,(255,255,255))
                    DISPLAYSURF.blit(text_win,(300,300))
                    DISPLAYSURF.blit(text_win_two,(300,400))
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_SPACE:
                pygame.quit()
                sys.exit()
            if event.key==pygame.K_k:
                for c in listt:
                    if c.y==10:
                        listt.remove(c)
                        count+=1
                        break
    if not ended:
        DISPLAYSURF.fill((0,0,0))
        for c in listt:
            c.draw(DISPLAYSURF)
            c.move()
        DISPLAYSURF.blit(text_one,(1000,600))
        DISPLAYSURF.blit(text_two,(100,600))
        DISPLAYSURF.blit(text_int,(900,100))
    
    FramesPerSec.tick(5)
    pygame.display.update()