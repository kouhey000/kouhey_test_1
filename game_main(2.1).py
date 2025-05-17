import pygame
import random
import math
#色の定義
WHITE = (255,255,255)
BLACK = (0,0,0)

class Target:
    def __init__(self,screen_width,screen_height,radius):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.color = (255,0,0)
        self.radius = radius
        self.reposition()  #インスタンスが呼ばれた時点で使いたいから
    
    def reposition(self):
        self.x = random.randint(self.radius,self.screen_width - self.radius)
        self.y = random.randint(self.radius,self.screen_height - self.radius)
    
    def draw(self,screen):
        pygame.draw.circle(screen,self.color,(self.x,self.y),self.radius)
    
    def is_click(self,mouse_x,mouse_y):
        distance  = math.hypot(self.x - mouse_x,self.y - mouse_y)
        return distance <= self.radius
    

class Game:  
    def __init__(self):  #ゲームの基本構成を中で完結しているため，引数がない
        pygame.init()

        self.screen_width = 600
        self.screen_height = 400
        self.screen  = pygame.display.set_mode((self.screen_width,self.screen_height))
        pygame.display.set_caption('クリックゲーム')
        self.score = 0
        self.font = pygame.font.SysFont(None,35)
        self.clock = pygame.time.Clock()

        self.target_red  = Target(self.screen_width,self.screen_height,radius=30) #ターゲット作成
        self.running = True
    
    def click(self,pos):
        mouse_x,mouse_y = pos
        if self.target_red.is_click(mouse_x,mouse_y):
            self.target_red.reposition()

   
    def run(self):
        while self.running :
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif  event.type ==pygame.MOUSEBUTTONDOWN:
                    self.click(event.pos)
                    print('OK')

            
            
            pygame.display.update()
    pygame.quit()

if __name__ == "__main__" :
    game = Game()
    game.run()