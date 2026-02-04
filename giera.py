import pygame 
import random
#import time
import math
 
pygame.init()
a = 60
screen = pygame.display.set_mode((a*10,a*10))
 
clock = pygame.time.Clock()
 
 
 
 
tablica = [[" " for _ in range(a)] for _ in range(a)]
 
for i in range(a):
    for j in range(a):
        if random.randint(0, 1) == 1:
            tablica[i][j] = "1"
        else:
            tablica[i][j] = "0"
 
 
def count_neighbors(tablica, i, j):
    rows = len(tablica)
    cols = len(tablica[0])
    directions = [(-1,0), (1,0), (0,-1), (0,1), (1,1), (-1,1), (1,-1),(-1,-1)]
 
    count = 0
    for dr, dc in directions:
        nr, nc = i + dr, j + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            if tablica[nr][nc] == "1":
                count += 1
    return count
smoothingvalue = 6


for k in range(15):  
    for i in range(a):
        for j in range(a):
            ile_n = count_neighbors(tablica, i, j)
            if tablica[i][j] == "1":
                if ile_n < 4:
                    tablica[i][j] = "0"
                else:
                    tablica[i][j] = "1"
            else:
                tablica[i][j] = "0"


class Player():
    def __init__(self, pos):
        self.posx = pos[0]
        self.posy = pos[1]
        
        
        
        
         
    def update(self,x,y):
        
        
        
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]: 
            self.posx + x
            self.posy +y
        
        
        
        if keys[pygame.K_s]: 
            self.posy += 1
        if keys[pygame.K_a]: 
            self.posx -= 1
        if keys[pygame.K_d]: 
            self.posx += 1
            
            
            
    def draw(self,screen,color):
        center = (self.posx,self.posy)
        pygame.draw.circle(screen,color,center,5)
        pygame.draw.line
        return center
    
    
    
    
        
class RayCast():
    
                
    def update(self,kont):
        print
        
    def drawline(self,screen,beginpoint,endpoint):
        linia = pygame.draw.line(screen,"lightblue",beginpoint,endpoint)
        return linia
        
                
key = pygame.key.get_pressed()
toggle = 1
togglebool = True
player = Player((100, 100))

while True:
    
    # Process player inputs.
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            player.posx, player.posy = pygame.mouse.get_pos()
            
        
        if event.type == pygame.KEYDOWN:
            
            if key[pygame.K_1]:

                togglebool = True
            elif key[pygame.K_2]:
                togglebool = False
        

        
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
 
    # Do logical updates here.
    # ...
    

    red = (255,0,0)
    listascian = []
    screen.fill((50,50,50))  # Fill the display with a solid color
 
    # Render the graphics here.
    # ...
    posmysz = pygame.mouse.get_pos()
    mid = (player.posx,player.posy)
    DLUGOSC = 200  

    dx = posmysz[0] - (a*10)/2
    dy = posmysz[1] - (a*10)/2

    
    dist = math.hypot(dx, dy)

    if dist != 0:
        dx /= dist
        dy /= dist

    end_x = mid[0] + dx * DLUGOSC
    end_y = mid[1] + dy * DLUGOSC
    endCoord = (end_x,end_y)
    
    
    tile_x = round(player.posx // 10)
    tile_y = round(player.posy // 10)


        
    
           
    
    
    player.draw(screen,red)
    
    
    
    
    
    
    
    raycast = RayCast()
    
    
   
    
    
    

        
        
    
    if togglebool == True:
    
    
        for i in range(a):
            for j in range(a):
                
                if tablica[i][j] == "1":
                    x = i*20
                    y = j*20
                    sciana = pygame.draw.rect(screen,(22, 25, 43 ),(x,y,20,20))
                    listascian.append(sciana)
                
    promien = []
    fov = 60
    skala  = (a*10)/fov
    for angle in range(0,fov): 
        DLUGOSC = 250 
        base_angle = math.atan2(dy, dx)  # kąt do myszki (rad)
        offset = math.radians(angle - 90/2)  # środek wachlarza

        endCoord = (
            mid[0] + math.cos(base_angle + offset) * DLUGOSC,
            mid[1] + math.sin(base_angle + offset) * DLUGOSC
)
     
        closest_hit = None
        min_dist = float("inf")   
                    
        for sciana in listascian:
            if sciana.clipline((mid,endCoord)):
                currentWall = sciana.clipline((mid,endCoord))
                if currentWall:
                    hit_point = currentWall[0]
                    ddx = hit_point[0] - mid[0]
                    ddy = hit_point[1] - mid[1]
                    dist = ddx*ddx + ddy*ddy    

                    if dist < min_dist:
                        min_dist = dist
                        closest_hit = hit_point
                        
                        
        if closest_hit:
            rejkast = raycast.drawline(screen,mid,(closest_hit)) 
            promien.append((rejkast,angle))  
            
    player.update((mid[0] + math.cos(base_angle) * DLUGOSC),(mid[1] + math.cos(base_angle) * DLUGOSC))
            
    print(len(promien))
    for drawing in range(len(promien)):
        miejsce = promien[drawing][1]
        koordy = promien[drawing][0]
        koordyw = koordy[2]
        koordyh = koordy[3]
        dlugosc = math.hypot(koordyw, koordyh)
        finaltouple = (miejsce,dlugosc)
        #pygame.draw.line(screen,(255-dlugosc,255-dlugosc/2.5,255-dlugosc/2.5),(miejsce*3.6,(a*10)/2),(miejsce*3.6,-dlugosc+300),4)
        pygame.draw.line(screen,(255-dlugosc,255-dlugosc,255-dlugosc),(miejsce*skala,(a*10)-dlugosc-30),(miejsce*skala,dlugosc+30),round(a*10/fov))
        
           
        
  
            
        
 
 
 
 
 
 
 
    pygame.display.flip()  # Refresh on-screen display
    #clock.tick(120)         # wait until next frame (at 60 FPS)