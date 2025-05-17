import pygame

#pygameの初期化
pygame.init()

#画面の作成
screen_height = 1350
screen_width = 830
screen = pygame.display.set_mode((screen_width,screen_height))

#色の作成
back_color = (255,255,255) #白色
RED = (255,0,0) #赤色
BLACK = (0,0,0) #黒色

#文字の設定
font = pygame.font.SysFont('None',35)

#メインループ
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(back_color)

    pygame.display.update()
pygame.quit()

