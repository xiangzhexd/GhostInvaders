import pygame, sys, os, time, math, json
import tkinter as tk
from tkinter import messagebox


# Width screen. Pixels
screenWidth = 800
# Height screen
screenHeight = 600
#
squareSize = 50
enemyList = []
towerList = []
bulletList = []
iconList = []
senderList = []
# initalize empty arrays of items on new map


colors = { # R,G,B
    'yellow':   (255,255,0),
    'lime':     (0,255,0),
    'darkblue': (0,0,255),
    'aqua':     (0,255,255),
    'magenta':  (255,0,255),
    'purple':   (128,0,128),
    'green':    (97,144,0),
    'purple':   (197,125,190),
    'brown':    (110,73,32),}

# load music from file mp3
def play_music(file, volume=0.3, loop=-1):
    pygame.mixer.music.load(file)
    pygame.mixer.music.set_volume(volume)
    pygame.mixer.music.play(loop)
# channel two for sound effect
def play_sound(file, volume=0.65):
    pygame.mixer.Sound(file).play(0)
def stop_music(): pygame.mixer.music.stop()
def imgLoad(file,size=None):
    image = pygame.image.load(file).convert_alpha()
    return pygame.transform.scale(image,size) if size else image

class Player:
    towers = [ # Name of towers
        'Ballista',
        'Swordsmen',
        'Catapult',
        'Wizard',
        'Archer',
        'Slime',
        'Demon King',
]


    def __init__(self):
        self.health = 5
        self.money = 650

#Instance of the class Player
player = Player()


# store images using a dictionary
EnemyImageArray = dict()
TowerImageArray = dict()
def loadImages():
    for tower in player.towers: TowerImageArray[tower] = imgLoad('towers/'+tower.lower()+'.png')
    # load selected tower
    #load the enemy 'ghost'
    ghost = imgLoad('enemies/ghostImg.png')
    EnemyImageArray['red'] = ghost
    width,height = ghost.get_size()
    for name in colors:
        image = ghost.copy()
        for x in range(width):
            for y in range(height):
                p = image.get_at((x,y))[:-1]
                if p not in ((0,0,0),(255,255,255)):
                    # check if in rgb colour bounds
                    c = colors[name]
                    r,g,b = p[0]*c[0]/255, p[0]*c[1]/255, p[0]*c[2]/255
                    image.set_at((x,y),(min(int(r),255),min(int(g),255),min(int(b),255)))
        EnemyImageArray[name] = image


def get_angle(a,b):
    return 180-(math.atan2(b[0]-a[0],b[1]-a[1]))/(math.pi/180)


class Map:
    # setup map
    def __init__(self):
        self.map = 'Graveyard'
        self.loadmap()


    def loadmap(self):
        self.targets = eval(open('maps/%s/targets.txt' % self.map,'r').read())
        self.waves = eval(open('maps/%s/waves.txt' % self.map,'r').read())


    def getmovelist(self):
        self.pathpoints = []
        for i in range(len(self.targets) - 1):
            a, b = self.targets[i:i+2]
        # Assuming a and b are coordinates (x1, y1) and (x2, y2)
            x1, y1 = a
            x2, y2 = b
        # Simple example: generating a few points along the line from a to b
            num_steps = 10  # Define how many points to generate between a and b
            for step in range(num_steps + 1):
                t = step / num_steps  # Linear interpolation factor
                x = x1 + t * (x2 - x1)
                y = y1 + t * (y2 - y1)
                self.pathpoints.append((x, y))


    def get_background(self):
        # load from background png
        background = imgLoad('maps/%s/image.png' % self.map)


        return background


mapvar = Map()
class Enemy:
    layers = [ # Name     Health    Speed      CashReward
        (       'red',      1,       1.0,           1),
        (     'darkblue',   1,       1.0,           1),
        (       'green',    1,       1.2,           1),
        (       'yellow',   1,       2.0,           1),]


    # initalize enemy
    def __init__(self,layer):
        self.layer = layer
        self.setLayer()
        self.targets = mapvar.targets # get path
        self.pos = list(self.targets[0])
        self.target = 0
        self.next_target()
        self.rect = self.image.get_rect(center=self.pos)
        self.distance = 0
        enemyList.append(self)


    def setLayer(self): self.name,self.health,self.speed,self.cashprize = self.layers[self.layer]; self.image = EnemyImageArray[self.name]
    def nextLayer(self): self.layer-=1; self.setLayer()


    def next_target(self):
        # check if the ghost reach the next target
        if self.target<len(self.targets)-1:
            self.target+=1; t=self.targets[self.target]; self.angle = 180-(math.atan2(t[0]-self.pos[0],t[1]-self.pos[1]))/(math.pi/180)
            self.vx,self.vy = math.sin(math.radians(self.angle)),-math.cos(math.radians(self.angle))
        # end game / player if so (no health)
        else: self.kill(); player.health -= (self.layer+1)

        #If enemy is killed, the cash reward for the player
    def hit(self,damage):
        player.money+=1
        self.health -= damage
        if self.health<=0:
            player.money+=self.cashprize
            self.nextLayer() if self.layer>0 else self.kill()

    #remove dead enemy and the killing effect
    def kill(self):
        enemyList.remove(self)
        play_sound('sounds/pop1.mp3', volume= 0.9)
       

    #enemy movement by calculatiing the data in the targets folder under the directory
    def move(self,frametime):
        speed = frametime*60*self.speed  
        a,b = self.pos,self.targets[self.target]
       
        a[0] += self.vx*speed
        a[1] += self.vy*speed
       
        if (b[0]-a[0])**2+(b[1]-a[1])**2<=speed**2: self.next_target()
        self.rect.center = self.pos
        self.distance+=speed

#Tower class
class Tower:
    def __init__(self,pos):
        self.targetTimer = 0
        self.rect = self.image.get_rect(center=pos)
        towerList.append(self)


    def takeTurn(self,frametime,screen):
        self.startTargetTimer = self.firerate
        self.targetTimer -= frametime
        if self.targetTimer<=0:
            enemypoint = self.target()
            if enemypoint:
                pygame.draw.line(screen,(255,255,255),self.rect.center,enemypoint)
                self.targetTimer=self.startTargetTimer
    def target(self):
        # for each enemy loop
        for enemy in sorted(enemyList,key=lambda i: i.distance,reverse=True):
            if (self.rect.centerx-enemy.rect.centerx)**2+(self.rect.centery-enemy.rect.centery)**2<=self.rangesq:
                self.angle = int(get_angle(self.rect.center,enemy.rect.center))
                self.image = pygame.transform.rotate(self.imagecopy,-self.angle)
                self.rect = self.image.get_rect(center=self.rect.center)
                enemy.hit(self.damage)
                return enemy.rect.center


class createTower(Tower):
    # generate the tower
    def __init__(self,tower,pos,info):
        self.tower = tower
        self.cost,self.firerate,self.range,self.damage = info
        self.rangesq = self.range**2


        # set properties (damage, firerate, range)
       
        self.image = TowerImageArray[tower]
        self.imagecopy = self.image.copy()
        self.angle = 0
        Tower.__init__(self,pos)


class Icon:
    # adjust icons of the towers here
    towers = { # Cost Fire Rate Range Damage
        'Ballista'         : [ 300, 1.5, 100, 1],
        'Swordsmen'        : [ 250, 1.3, 70, 1],
        'Catapult'       : [ 400, 3.0, 300, 2],
        'Wizard'   : [ 450, 1.0, 90, 1],
        'Archer'        : [ 650, 1.0, 110, 1],
        'Slime'         : [ 325, 1.1, 100, 1],
        'Demon King'        : [ 3000, 0.15, 200, 1],
        }


    def __init__(self,tower):
        # initalize tower and it's properties
        self.tower = tower
        self.cost,self.firerate,self.range,self.damage = self.towers[tower]
        iconList.append(self)
        self.img = pygame.transform.scale(TowerImageArray[tower],(41,41))
        i = player.towers.index(tower); x,y = i%2,i//2
        self.rect = self.img.get_rect(x=700+x*(41+6)+6,y=100+y*(41+6)+6)


def dispText(screen,wavenum):
    #font = pygame.font.Font('C:/Windows/Fonts/ARCHRISTY.ttf',18)
    font = pygame.font.SysFont('arial', 18)
    # Feel free to change the font here
    h = font.get_height()+2
    strings = [('Round: %d/%d' % (wavenum,len(mapvar.waves)),(200,20)),
               (str(player.money),(730,15)),
               # adjust player values here
               (str(max(player.health,0)),(730,45))]
               # set player health
    for string,pos in strings:
        text = font.render(string,2,(0,0,0))
        screen.blit(text,text.get_rect(midleft=pos))


# Block Transfer, and .blit() is how you copy the contents of one Surface to another
def drawTower(screen,tower,selected):
    screen.blit(tower.image,tower.rect)
    if tower == selected:
        rn = tower.range
        surface = pygame.Surface((2*rn,2*rn)).convert_alpha(); surface.fill((0,0,0,0))
        pygame.draw.circle(surface,(0,255,0,85),(rn,rn),rn)
        screen.blit(surface,tower.rect.move((-1*rn,-1*rn)).center)


    elif tower.rect.collidepoint(pygame.mouse.get_pos()):
        rn = tower.range
        surface = pygame.Surface((2*rn,2*rn)).convert_alpha(); surface.fill((0,0,0,0))
        pygame.draw.circle(surface,(255,255,255,85),(rn,rn),rn)
        screen.blit(surface,tower.rect.move((-1*rn,-1*rn)).center)


def selectedIcon(screen,selected):
    mpos = pygame.mouse.get_pos()
    # using active mouse position
    image = TowerImageArray[selected.tower]
    rect = image.get_rect(center=mpos)
    screen.blit(image,rect)


    collide = False
    rn = selected.range
    surface = pygame.Surface((2*rn,2*rn)).convert_alpha(); surface.fill((0,0,0,0))
    pygame.draw.circle(surface,(255,0,0,75) if collide else (0,0,255,75),(rn,rn),rn)
    screen.blit(surface,surface.get_rect(center=mpos))


def selectedTower(screen,selected,mousepos):
    selected.genButtons(screen)
    for img,rect,info,infopos,cb in selected.buttonlist:
        screen.blit(img,rect)
        if rect.collidepoint(mousepos): screen.blit(info,infopos)


def drawIcon(screen,icon,mpos,font):
    screen.blit(icon.img,icon.rect)


    if icon.rect.collidepoint(mpos):
        text = font.render("%s Tower (%d)" % (icon.tower,icon.cost),2,(0,0,0))
        textpos = text.get_rect(right=700-6,centery=icon.rect.centery)
        screen.blit(text,textpos)

#the class use the data in wave files to retrieve the information of enemy
class Sender:
    def __init__(self,wave):
        self.wave = wave; self.timer = 0; self.rate = 1
        self.enemies = []; enemies = mapvar.waves[wave-1].split(',')
        for enemy in enemies:
            amount,layer = enemy.split('*')
            self.enemies += [eval(layer)-1]*eval(amount)
        senderList.append(self)


    def update(self,frametime,wave):
        if player.health <= 0:
            pygame.quit()
            sys.exit()
        if not self.enemies:
            if not enemyList: senderList.remove(self); wave+=1; player.money+=99+self.wave
        elif self.timer > 0: self.timer -= frametime
        else: self.timer = self.rate; Enemy(self.enemies[0]); del self.enemies[0]
        return wave
#This function handles the mouse and keyboard input, like quit, start the wave and speed up the game.etc
def workEvents(selected,wave,speed):
    for event in pygame.event.get():
        if event.type == pygame.QUIT: pygame.quit(); sys.exit()
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 3: selected = None
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if selected in towerList: selected = None
            elif selected in iconList:
                if player.money>=selected.cost:
                    rect = selected.img.get_rect(center=event.pos)
                    collide = False
                    if not collide: player.money-=selected.cost; selected = createTower(selected.tower,event.pos,selected.towers[selected.tower])


            for obj in iconList + (towerList if not selected else []):
                if obj.rect.collidepoint(event.pos): selected = obj; break
                #if users' health <= 0, the game automatically stop
        if player.health <= 0:
            pygame.quit()
            sys.exit()

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not enemyList:
                if wave<=len(mapvar.waves): Sender(wave)
                else: print('Congratulations!! You survived the swarm')


            if event.key == pygame.K_k and selected in towerList: player.money+=int(selected.cost*0.9); towerList.remove(selected); selected = None
            if event.key == pygame.K_w and speed<10: speed+=1
            if event.key == pygame.K_s and speed>1: speed-=1
    return selected,wave,speed
#The  main funcion
def main():
    pygame.init()
    os.environ['SDL_VIDEO_CENTERED'] = '1'
    pygame.display.set_caption('Ghost Invaders')
    screen = pygame.display.set_mode((screenWidth, screenHeight))
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 20)


    mapvar.getmovelist()

    # Create the background surface
    background = pygame.Surface((800, 600))
    background.set_colorkey((0, 0, 0))

    # Load the existing images
    heart = imgLoad('images/hearts.png')
    money = imgLoad('images/moneySign.png')
    plank = imgLoad('images/plankBlank.png')  # Load plank for the right edge
    grass = imgLoad('images/grass.png')  # Load grass for the bottom edge

    # Get the size of the plank and grass images
    plank_w, plank_h = plank.get_size()
    grass_w, grass_h = grass.get_size()

    # 1. Fill the bottom with grass images first
    for y in range(3):  # 3 rows of grass
        for x in range(screenWidth // grass_w):
            background.blit(grass, (x * grass_w, screenHeight - (y + 1) * grass_h))  # Grass at the bottom

    # 2. Fill the right edge with plank images on top of the grass
    for y in range(screenHeight // plank_h):
        background.blit(plank, (screenWidth - plank_w, y * plank_h))  # Planks on the right edge

    # Blit money and heart images
    background.blit(money, (screenWidth - plank_w + 6, plank_h // 2 - money.get_height() // 2))
    background.blit(heart, (screenWidth - plank_w + 6, plank_h + plank_h // 2 - heart.get_height() // 2))

    # New Code: Load the new image and blit it
    # Load the new image
    # Load the new image
    new_image = imgLoad('images/situni.png')

    # Specify the scaling factor
    scale = 0.25

    # Scale the image using the factor directly
    scaled_new_image = pygame.transform.scale(new_image, 
        (int(new_image.get_width() * scale), int(new_image.get_height() * scale)))

    # Specify the coordinates for the new image
    x, y = 100, 400  # Example coordinates

    # Blit the scaled image onto the background
    background.blit(scaled_new_image, (x, y))


    level_img = mapvar.get_background()
    loadImages()
    for tower in player.towers:
        Icon(tower)
    selected = None
    speed = 3
    wave = 1
    play_music('music/maintheme.mp3')

#login prompt here

    while True:
        starttime = time.time()
        clock.tick(60)
        frametime = (time.time() - starttime) * speed
        screen.blit(level_img, (0, 0))
        mpos = pygame.mouse.get_pos()


        if senderList:
            wave = senderList[0].update(frametime, wave)


        z0, z1 = [], []
        for enemy in enemyList:
            d = enemy.distance
            if d < 580:
                z1 += [enemy]
            elif d < 950:
                z0 += [enemy]
            elif d < 2392:
                z1 += [enemy]
            elif d < 2580:
                z0 += [enemy]
            else:
                z0 += [enemy]


        for enemy in z0:
            enemy.move(frametime)
            screen.blit(enemy.image, enemy.rect)
        for enemy in z1:
            enemy.move(frametime)
            screen.blit(enemy.image, enemy.rect)


        for tower in towerList:
            tower.takeTurn(frametime, screen)
            drawTower(screen, tower, selected)


        screen.blit(background, (0, 0))


        for icon in iconList:
            drawIcon(screen, icon, mpos, font)
        selected, wave, speed = workEvents(selected, wave, speed)
        if selected and selected.__class__ == Icon:
            selectedIcon(screen, selected)
        dispText(screen, wave)


        pygame.display.flip()


if __name__ == '__main__':
    main()


