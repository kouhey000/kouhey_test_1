import pygame
import random
import math

#pygameの初期化
pygame.init()

#画面の作成
screen_height = 400
screen_width = 600
screen = pygame.display.set_mode((screen_width,screen_height))

#色の作成
back_color = (255,255,255) #白色
RED = (255,0,0) #赤色
BLACK = (0,0,0) #黒色
BLUE = (0,0,255)
#文字の設定
font = pygame.font.SysFont('None',35)
#ターゲットの作成
target_radius = 30
target_x = random.randint(target_radius,screen_width-target_radius)
target_y = random.randint(target_radius,screen_height - target_radius)
target_x1 =  random.randint(target_radius,screen_width-target_radius)
target_y1 = random.randint(target_radius,screen_height - target_radius)

#スコア
score = 0
max_score =5
time = 0
#メインループ
running = True
game_clear = False
game_clear_time = 0
limit_time = 10000
clear_time =0
start_time = pygame.time.get_ticks()
game_over = False
level = 1
max_level = 5
except_color = 'RED'

while running:
    elpasted_time = pygame.time.get_ticks() - start_time 
    time = (limit_time - elpasted_time) // 1000    #残り時間の計算

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.MOUSEBUTTONDOWN  :
            mouse_x,mouse_y =event.pos

            #レベル1:赤をタップすればいい
            if level ==1:
                distance = math.hypot(target_x - mouse_x,target_y - mouse_y)
                if distance <=target_radius:
                    print('OK')
                    score +=1
                    target_x = random.randint(target_radius,screen_width-target_radius)
                    target_y = random.randint(target_radius,screen_height - target_radius)
            #レベル2:赤⇒黒の順番でタップする必要がある
            elif level >=2:
                distance = math.hypot(target_x - mouse_x,target_y -mouse_y)  #赤色
                distance1 = math.hypot(target_x1 - mouse_x,target_y1 -mouse_y) #青色
                if except_color == 'RED':   #指定の色を赤
                    if  distance <=target_radius:
                        print('OK')
                        score +=1
                        except_color ='BLUE'
                        target_x = random.randint(target_radius,screen_width-target_radius)
                        target_y = random.randint(target_radius,screen_height - target_radius)
                    elif distance1 <=target_radius:  #青色を選んだ時
                        print('wrong')
                        limit_time -=1000

                elif except_color == 'BLUE':   #指定の色を青色
                    if  distance1 <=target_radius:
                        print('OK')
                        score +=1
                        except_color = 'RED'
                        target_x1 = random.randint(target_radius,screen_width-target_radius)
                        target_y1 = random.randint(target_radius,screen_height - target_radius)
                    elif distance <=target_radius:   #赤色を選んだ時
                        print('wrong')
                        limit_time -=1000
                  
       
    screen.fill(back_color)
    pygame.draw.circle(screen,RED,(target_x,target_y),target_radius)
    score_text = font.render("score: " + str(score), True, BLACK)
    screen.blit(score_text,(10,10))
    time_text = font.render('time:' + str(max(0,time)),True,BLACK)
    screen.blit(time_text,(10,70))
    level_text = font.render('level:' +str(level),True,BLACK)
    screen.blit(level_text,(10,40))
                
    
    if score >= max_score and level < max_level :  #レベルアップする条件
        score =0
        start_time = pygame.time.get_ticks()
        level +=1
        print('level up!!!')
    


    if level == max_level and not game_clear:   #ゲームクリアの条件
        game_clear =True
        game_clear_time = pygame.time.get_ticks()
        print('Game Clear!!')

    if  clear_time >= time and not game_over:#ゲームオーバーになる条件
        game_over = True
        game_over_time = pygame.time.get_ticks()#ゲームオーバーになった時間を保存
        print('game Over!!!')

    if level >= 2: #レベルアップした後
        pygame.draw.circle(screen,BLUE,(target_x1,target_y1),target_radius)
        level2_text = font.render('1:RED 2:BLUE',True,BLACK)
        screen.blit(level2_text,(300,10))
          



    if game_clear:    #ゲームクリアなら
        screen.fill(back_color)
        clear_text = font.render('Game Clear!!!',True,BLACK)
        screen.blit(clear_text,(screen_width // 2 - clear_text.get_width() // 2, screen_height // 2))
        time = 0 #ゲームクリアした時間を保存，０秒にさせない
        pygame.display.update()
        if pygame.time.get_ticks() - game_clear_time >= 5000:
            running = False

    if game_over: #ゲームオーバーしたなら
        screen.fill(back_color)
        over_text = font.render('Game Over!!',True,BLACK)
        screen.blit(over_text,(screen_width // 2 - over_text.get_width() // 2, screen_height // 2))
        pygame.display.update()
        if pygame.time.get_ticks() - game_over_time >=5000:
            running =False

    pygame.display.update()
pygame.quit()

