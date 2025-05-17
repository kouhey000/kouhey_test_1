import pygame
import random
import math
#色の定義
WHITE = (255,255,255)
BLACK = (0,0,0)




class Game:  
    def __init__(self):  #ゲームの基本構成を中で完結しているため，引数がない
        pygame.init()

        self.screen_width = 600
        self.screen_height = 400
        self.screen  = pygame.display.set_mode((self.screen_width,self.screen_height))
        pygame.display.set_caption('クリックゲーム')

        self.font = pygame.font.SysFont(None,35)
        self.clock = pygame.time.Clock()

        self.running = True
    
    def run(self):
        while self.running :
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            self.screen.fill(WHITE)

            pygame.display.update()
    pygame.quit()

if __name__ == "__main__" :
    game = Game()
    game.run()