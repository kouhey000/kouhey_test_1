import pygame
import random
import math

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

#ターゲットの作成
target_radius = 30
target_x = random.randint(target_radius,screen_width-target_radius)
target_y = random.randint(target_radius,screen_height - target_radius)

#メインループ
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x,mouse_y =event.pos
            distance = math.hypot(target_x - mouse_x,target_y - mouse_y)
            if distance <=target_radius:
                print('OK')
                target_x = random.randint(target_radius,screen_width-target_radius)
                target_y = random.randint(target_radius,screen_height - target_radius)

    screen.fill(back_color)
    pygame.draw.circle(screen,RED,(target_x,target_y),target_radius)
    pygame.display.update()
pygame.quit()

