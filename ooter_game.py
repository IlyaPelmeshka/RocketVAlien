#Создай собственный Шутер!
from pygame import *
from random import randint
class GameSprite(sprite.Sprite):
    def __init__(self,player_img,player_x,player_y,player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_img),(65,65))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image,(self.rect.x,self.rect.y))
class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_RIGHT]:
            self.rect.x += self.speed
        if keys[K_LEFT]:
            self.rect.x -= self.speed
    def fire (self):
        bullet = Bullet('bullet.png', self.rect.centerx, self.rect.top, -15)
        bullets.add(bullet)
            
            
class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost
        if self.rect.y > win_height:
            self.rect.x = randint(0,700)
            self.rect.y = 0
            lost += 1
class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()

    
score = 0
lost = 0  
FPS = 120
win_width = 700
win_height = 500
window = display.set_mode((win_width,win_height))
display.set_caption('Космический шутер')
backround = transform.scale(image.load('galaxy.jpg'),(win_width, win_height))
space_ship = Player('rocket.png',600,435,25)
mixer.init()
mixer.music.load('Space.mp3')
mixer.music.play()
mixer.music.set_volume(0.3)
game = True
enemyes = sprite.Group()
bullets = sprite.Group()
finish = False
font.init()
fon1t = font.SysFont('Arial',40)
for i in range(6):
    enemy = Enemy('ufo.png',randint(0,700),0,randint(5,19))
    enemyes.add(enemy)
while game:
    for i in event.get():
        if i.type == QUIT:
            game = False
        if i.type == KEYDOWN:
            if i.key == K_SPACE:
                space_ship.fire()
    if not finish:
        window.blit(backround,(0,0))
        sprite_list = sprite.groupcollide(enemyes,bullets,True,True)
        for i in sprite_list:
            score += 1
            enemy = Enemy('ufo.png',randint(0,700),0,randint(5,15))
            enemyes.add(enemy)

        if sprite.spritecollide(space_ship,enemyes,False):
            text_lose = fon1t.render('YOU LOSE! :<', 1 ,(255, 0, 0))
            window.blit(text_lose,(250,200))
            finish = True
            display.update()
        if lost == 10:
            text_lose = fon1t.render('YOU LOSE! :<', 1 ,(255, 0, 0)) 
            window.blit(text_lose,(250,200))
            finish = True
            display.update()
        if score == 20:  
            text_win = fon1t.render('YOU WIN ^_^',1,(0,255,0))
            window.blit(text_win,(250,200))
            finish = True 
            display.update()
        text_miss = fon1t.render('Пропущено:' + str(lost), 4, (121,6,4))
        text_score = fon1t.render('Счёт' + str(score), 4 ,(0, 0, 128))
        window.blit(text_score,(0,30))
        window.blit(text_miss,(0,0))
        space_ship.reset()
        space_ship.update()
        bullets.update()
        bullets.draw(window)
        enemyes.update()
        enemyes.draw(window)
    display.update()
    time.delay(FPS)
