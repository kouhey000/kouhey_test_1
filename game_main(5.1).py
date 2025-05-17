import pygame
import random
import math
#色の定義
WHITE = (255,255,255)
BLACK = (0,0,0)

class Target:
    def __init__(self,color, screen_width,screen_height,radius):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.radius = radius
        self.color = color 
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

        #画面処理
        self.screen_width = 600
        self.screen_height = 400
        self.screen  = pygame.display.set_mode((self.screen_width,self.screen_height))
        pygame.display.set_caption('クリックゲーム')

        #スコア
        self.score = 0
        self.max_score = 5
        self.font = pygame.font.SysFont(None,35)

        #レベル
        self.level = 1
        self.max_level = 5
        self.except_color = 'RED'



        #時間
        self.clock = pygame.time.Clock()
        self.limited_time = 10000
        self.start_time = pygame.time.get_ticks()
        #ターゲット
        self.target_red  = Target((255,0,0),self.screen_width,self.screen_height,radius=30) #ターゲット作成
        self.target_blue = Target((0,0,255),self.screen_width,self.screen_height,radius=30)
        #条件
        self.running = True
        self.game_clear = False
        self.game_over = False


    def click(self,pos):
        mouse_x,mouse_y = pos
        if self.level == 1:
            if self.target_red.is_click(mouse_x,mouse_y):
                print('OK')
                self.score +=1
                self.target_red.reposition()

        else:
            red_hit =self.target_red.is_click(mouse_x,mouse_y)
            blue_hit = self.target_blue.is_click(mouse_x,mouse_y)
            
            if self.except_color =='RED':
                if red_hit:
                    print('OK')
                    self.score +=1
                    self.except_color ='Blue'
                    self.target_red.reposition()
                elif blue_hit:
                    self.limited_time -=1000
                    print('wrong')
            elif self.except_color =='Blue':
                if blue_hit:
                    print('OK')
                    self.score +=1
                    self.except_color ='RED'
                    self.target_blue.reposition()
                    
                elif red_hit:
                    self.limited_time -=1000
                    print('wrong')
    


    def draw_text(self,time_left):
        self.screen.blit(self.font.render('Score:' + str(self.score),True,BLACK),(10,10))
        self.screen.blit(self.font.render('Level:' + str(self.level),True,BLACK),(10,40))
        self.screen.blit(self.font.render('Time:' + str(time_left),True,BLACK),(10,70)) #外部から渡される変数 属性ではない

        if self.level >=2:
            self.screen.blit(self.font.render('1:RED  2:BLUE',True,BLACK),(300,10))
        
    def draw_center_text(self,text):
        text_suface = self.font.render(text,True,BLACK)
        x = (self.screen_width - text_suface.get_width()) // 2
        y = self.screen_height // 2
        self.screen.blit(text_suface, (x, y))

    
    def run(self):
        while self.running :
            elpasted_time = pygame.time.get_ticks() - self.start_time   #リアルタイムの時間
            time_left = (self.limited_time - elpasted_time) //1000  #残り時間

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif  event.type ==pygame.MOUSEBUTTONDOWN:
                    self.click(event.pos)
                if self.score >=self.max_score :
                        print('Level Up!!')
                        self.score = 0
                        self.level +=1
                        self.start_time = pygame.time.get_ticks()

                if self.level == self.max_level and not self.game_clear:
                        print('game Clear!!')
                        self.game_clear = True
                        self.game_clear_time = pygame.time.get_ticks()


                if time_left <= 0 and not self.game_over:
                        print('Game Over!!')
                        self.game_over = True
                        self.game_over_time = pygame.time.get_ticks()

            #描画処理
            self.screen.fill(WHITE)

            if self.game_clear:#ゲームクリアしたとき
                self.draw_center_text('Game Clear!!')
                if pygame.time.get_ticks() - self.game_clear_time >=5000:
                    self.runnning = False
            elif self.game_over:
                self.draw_center_text('Game Over!!')
                if pygame.time.get_ticks() - self.game_over_time >=5000:
                    self.running = False
            else:       #通常のゲーム状態のとき
                self.target_red.draw(self.screen)
                self.draw_text(time_left)
                if self.level >=2:
                    self.target_blue.draw(self.screen)
                    
            

            
            pygame.display.update()
    pygame.quit()

if __name__ == "__main__" :
    game = Game()
    game.run()