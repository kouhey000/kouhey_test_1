# クラスとは．．．．「似た性質を持つものをまとめた設計図である」
#例えば
  #  ・ゲームの中で「ターゲット」は複数個でてくる
  #  ・どれも「位置」，「大きさ」，「色」があって
  #  ・「描画」，「当たり判定」などの動作も同じ
#このように共通した特徴や動作をまとめて，一つのひな型にするのがクラス



import pygame
import math
import random

#色定義
WHITE = (255,255,255)
RED = (255,0,0)
BLUE = (0,0,255)
BLACK = (0,0,0)

class Target :
    def __init__(self,color,radius,screen_width,screen_height):     #初期状態を決めるもの， 変わらない性質
        self.color = color
        self.radius = radius
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.random_position()   #ターゲットの初期位置を画面内のランダムな場所にきめる
    
    def random_position(self): #ターゲットのｘ座標，ｙ座標をランダムに決定する   #ランダムに変わるもの  変わる性質
        self.x = random.randint(self.radius,self.screen_width - self.radius)
        self.y = random.randint(self.radius,self.screen_height - self.radius)
    
    def draw(self,screen): #ターゲットを画面に描画する関数
        pygame.draw.circle(screen,self.color,(self.x,self.y),self.radius)
    
    def is_clicked(self,mouse_x,mouse_y):#マウスでこのターゲットをクリックしたか？を判定する
        distance = math.hypot(self.x - mouse_x,self.y - mouse_y)
        return distance <= self.radius   #当たり判定を返す

class Game:
    def __init__(self):
        pygame.init()
        self.screen_width = 600
        self.screen_height = 400
        self.screen = pygame.display.set_mode((self.screen_width,self.screen_height))
        self.font = pygame.font.SysFont(None,35)
        self.clock = pygame.time.Clock()
        self.runnning = True
        self.blue_hit = False
        #ゲーム状態
        self.level = 1
        self.max_level = 5
        self.score = 0
        self.max_score =5
        self.limit_time = 10000
        self.start_time = pygame.time.get_ticks()

        #クリア，オーバー状態
        self.game_clear = False
        self.game_clear_time =0
        self.game_over = False
        self.game_over_time = 0

         #追加，５色リスト
        self.color_list = [
            (255, 0, 0),     # 赤
            (0, 0, 255),     # 青
            (0, 200, 0),     # 緑
            (255, 215, 0),   # 黄
            (160, 32, 240),  # 紫
        ]

        #ターゲット作成
        self.targets = [Target(self.color_list[0], 30 ,self.screen_width, self.screen_height)]

        self.tap_order = [] #正しい順番(色)
        self.current_index = 0  #今押すべきターゲットの順番

        
    def handle_clik(self,pos):
            mouse_x,mouse_y = pos
          
            for target in self.targets:
              
                if target.is_clicked(mouse_x,mouse_y):
                    if self.level >=2:
                    #正しい順番で押された色かチェック
                        if self.current_index < len(self.tap_order):   
                            if target.color == self.tap_order[self.current_index]:
                                self.score +=1
                                self.current_index += 1
                                target.random_position()
                                break
                    
                            else :
                            #間違った色なら制限時間を1秒減らす
                                self.start_time +=1000
                    else:
                    #レベル1の時はどれでもOK
                        self.score +=1
                        target.random_position()
                    break
            

    def draw_text(self,time_left):
        self.screen.blit(self.font.render('Score:' + str(self.score),True,BLACK),(10,10))
        self.screen.blit(self.font.render('Level:' + str(self.level),True,BLACK),(10,40))
        self.screen.blit(self.font.render('Time:' + str(time_left),True,BLACK),(10,70))  #外部から渡される変数だからら

        #レベル2以上では「今押すべき色」を表示
        if self.level >=2 and self.current_index <len(self.tap_order):
            current_color = self.tap_order[self.current_index]
            color_name = self.get_color_name(current_color)
            self.screen.blit(self.font.render('current :' + color_name,True,BLACK),(250,10))

    def get_color_name(self,color):
        if color == (255,0,0): return "RED"
        if color ==(0,0,255) : return "BLUE"
        if color == (0,200,0): return "GREEN"
        if color == (255,215,0): return "YELLOW"
        if color == (160,32,240): return "PURPLE"
        return "UNKNOWN"
    

    def run(self):
        while self.runnning:
            elpasted_time =  pygame.time.get_ticks() - self.start_time
            time_left = (self.limit_time - elpasted_time) // 1000 

            for event in pygame.event.get():
                if event.type ==pygame.QUIT:
                    self.runnning = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    self.handle_clik(event.pos)
            
            #ゲームクリア・オーバー判定
            if self.score >= self.max_score and self.level < self.max_level:
                self.level += 1
                self.score = 0
                self.start_time = pygame.time.get_ticks()
                print('g')
                #レベルに応じてターゲットを追加(最大5つまで)
                if self.level <= len(self.color_list):
                    new_color = self.color_list[self.level - 1]
                    self.targets.append(Target(new_color,30,self.screen_width,self.screen_height))
                
                #レベル2以上なら，tap_orderをランダムにシャッフルする
                if self.level >=2:
                    self.tap_order = []
                    for _ in range(self.max_score):
                        colors = [target.color for target in self.targets]
                        random.shuffle(self.tap_order)
                        self.tap_order.extend(colors)
                else:
                    self.tap_order = [] #どれを選んでもOK
                self.current_index = 0 #順番を最初に戻すための処理

            #ゲームクリア処理    
            if  self.level == self.max_level and not self.game_clear:
                self.game_clear = True
                self.game_clear_time = pygame.time.get_ticks()
            
            #ゲームオーバー処理
            if time_left <= 0 and  not self.game_over:
                self.game_over = True
                self.game_over_time = pygame.time.get_ticks()
        
            #描画処理
            self.screen.fill(WHITE)
            if self.game_clear:
                self.draw_center_text('Game Clear!!')
                if pygame.time.get_ticks() - self.game_clear_time >=5000:
                    self.runnning = False
            
            elif self.game_over:
                self.draw_center_text('Game Over')
                if pygame.time.get_ticks() - self.game_over_time >=5000:
                    self.runnning =False
            else:
                self.draw_text(time_left)
                for target in self.targets:
                    target.draw(self.screen)
            pygame.display.update()
            self.clock.tick(60)

        pygame.quit()

    def draw_center_text(self, text):
        text_surface = self.font.render(text, True, BLACK)
        x = (self.screen_width - text_surface.get_width()) // 2
        y = self.screen_height // 2
        self.screen.blit(text_surface, (x, y))

# 実行
if __name__ == "__main__":
    game = Game()
    game.run()




