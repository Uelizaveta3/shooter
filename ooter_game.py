#Создай собственный Шутер!
from pygame import *
from random import randint

lost = 0
win = 0
hp = 5

main_win = display.set_mode((700,500))
display.set_caption('Шутер')

background = transform.scale(
    image.load('galaxy.jpg')
, (700,500))

#пули
bullets = sprite.Group()
# bul = Bullet(4,0,0,'bullet.png')
# bullets.add(bul)

class GameSprite(sprite.Sprite):
    def __init__ (self, speed, x, y, img, size=(65,70)):
        super().__init__()
        self.speed = speed
        self.size = size
        self.image = transform.scale(
            image.load(img), self.size)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def reset(self):
        main_win.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < 620:
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullet(3,self.rect.centerx,self.rect.top,'bullet.png',(20,25))
        bullets.add(bullet)

class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y <= 0:
            self.kill()

class Enemy(GameSprite):
    def update(self):
        global lost
        if self.rect.y <= 520:
            self.rect.y += self.speed
        else:
            self.rect.y = 0
            lost += 1
        if self.rect.y == 0:
            self.rect.x = randint(40,680)
    def is_collide(self):
        pass

class Asteroid(GameSprite):
    def update(self):
        if self.rect.y <= 520:
            self.rect.y += self.speed
        else:
            self.rect.y = 0
        if self.rect.y == 0:
            self.rect.x = randint(40,680)
    def is_collide(self):
        pass

mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()

clock = time.Clock()
FPS = 60

hero = Player(8,320,415,'rocket.png',(65,85))

#монстры
monsters = sprite.Group()
m1 = Enemy(randint(1,3),randint(40,680),40,'ufo.png',(80,65)) 
m2 = Enemy(randint(1,3),randint(40,680),40,'ufo.png',(80,65)) 
m3 = Enemy(randint(1,3),randint(40,680),40,'ufo.png',(80,65)) 
m4 = Enemy(randint(1,3),randint(40,680),40,'ufo.png',(80,65)) 
m5 = Enemy(randint(1,3),randint(40,680),40,'ufo.png',(80,65)) 
monsters.add(m1)
monsters.add(m2)
monsters.add(m3)
monsters.add(m4) 
monsters.add(m5)

#астероиды
asteroids = sprite.Group()
a1 = Asteroid(randint(1,3),randint(40,680),40,'asteroid.png',(80,65)) 
a2 = Asteroid(randint(1,3),randint(40,680),40,'asteroid.png',(80,65)) 
a3 = Asteroid(randint(1,3),randint(40,680),40,'asteroid.png',(80,65)) 
asteroids.add(a1)
asteroids.add(a2)
asteroids.add(a3)

#пули
# bullets = sprite.Group()
# bul = Bullet(3,340,420,'bullet.png',(20,25))
# bullets.add(bul)

fire = mixer.Sound('fire.ogg')

# hit = mixer.Sound('hit.ogg')

game = True
finish = False

#шрифты
font.init()
font2 = font.SysFont('Arial',30)
font1 = font.SysFont('Arial', 60)
blunder = font2.render(
    'пропущенно: '+ str(lost), True, (255,255,255)
)
count = font2.render(
    'счет:'+str(win), True, (255,255,255)
)

Win = font1.render(
    'YOU WIN!', True, (50, 205, 50)
)

Lose = font1.render(
    'YOU LOSE!', True, (139, 0, 0)
)

Hp = font1.render(
    str(hp), True, (0, 100, 0)
)

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
        elif e.type == KEYDOWN:
            if e.key  == K_SPACE:
                fire.play()
                hero.fire()
    if finish != True:
        main_win.blit(background, (0,0))
        hero.update()
        hero.reset()
        # hero.fire()
        monsters.draw(main_win)
        monsters.update()
        bullets.draw(main_win)
        bullets.update()
        asteroids.draw(main_win)
        asteroids.update()
        blunder = font2.render(
    'пропущенно: '+ str(lost), True, (255,255,255)
)
        count = font2.render(
    'счет: '+ str(win), True, (255,255,255)
)
        #цвет хп
        if hp == 5:
            life_color = (0, 100, 0)
        if hp == 4:
            life_color = (50, 205, 50)
        if hp == 3:
            life_color = (255, 69, 0)
        if hp == 2:
            life_color = (255, 0, 0)
        if hp == 1:
            life_color = (139, 0, 0)
        if hp == 0:
            life_color = (0, 0, 0)

        Hp = font1.render(
    str(hp), True, life_color
)   
        main_win.blit(Hp,(630,10))
        main_win.blit(blunder,(10,60))
        main_win.blit(count,(10,20))
        sprites_list = sprite.groupcollide(
    monsters,bullets,True,True)
        fall_list = sprite.spritecollide(
    hero,monsters,False)
        for fall in fall_list:
            fall.kill()
            m1 = Enemy(randint(1,3),randint(40,680),40,'ufo.png',(80,65))
            monsters.add(m1)
            monsters.update()
            # hero.hit()             

        asteroids_list = sprite.groupcollide(
            bullets,asteroids,True,False
        )

        ast_fall = sprite.spritecollide(
            hero,asteroids,False
        )
        for ast in ast_fall:
            ast.kill()
            a1 = Asteroid(randint(1,3),randint(40,680),40,'asteroid.png',(80,65))
            asteroids.add(a1)
            asteroids.update()
            # hero.hit()

        for i in sprites_list:
            win +=1
            m1 = Enemy(randint(1,3),randint(40,680),40,'ufo.png',(80,65))
            monsters.add(m1)
            monsters.update()
    # if fall_list or lost >= 3 or ast_fall:
    #     finish = True
    #     main_win.blit(Lose,(240,225))
    if fall_list or ast_fall:
        hp -= 1
    if hp <= 0 or lost >= 10:
        finish = True
        main_win.blit(Lose,(240,225))
    if win > 10:
        finish = True
        main_win.blit(Win,(240,225))
    clock.tick(FPS)
    display.update()

