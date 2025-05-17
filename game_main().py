import pygame
import random
import math


pygame.init()

############# 画面を作る #######################

screen_width = 1350
screen_height = 830
screen = pygame.display.set_mode((screen_width,screen_height))

########### タイトルを作成する ####################

pygame.display.set_caption('クリックゲーム')

########### 色を決める#############

background_color = (255,255,255) #白色
target_color  = (255,0,0) #赤色
BLACK = (0,0,0)

########## 文字を決める ###########
font = pygame.font.SysFont('None',36)

######### スコアの初期化 ###########
score = 0

######## 最大スコア #############
max_score = 5
########## テキスト作成 ############
text = font.render('Click Game',True,BLACK)


########## ターゲットの設定 #########################

    #ターゲットの大きさ
target_radius = 30 #半径30ピクセル
    #ターゲットのx座標
target_x = random.randint(target_radius,screen_width - target_radius) #random.randint(最小,最大)
    #ターゲットのy座標
target_y = random.randint(target_radius,screen_height - target_radius)


########### メインループ ##################
running = True
clicked = False #クリック状態を管理
game_over = False
game_over_time = 0
while running:
    for event in pygame.event.get():
        if event.type ==pygame.QUIT:
            running = False     
    #クリックされたら
    if event.type ==pygame.MOUSEBUTTONDOWN:
        mouse_x,mouse_y = event.pos  #クリックした座標を取得
        #ターゲットとの距離を取得
        distance = math.hypot(target_x - mouse_x,target_y - mouse_y)
        #距離がターゲットの半径以内,または，クリック状態がFalseなら
        if distance <=target_radius and not clicked:
            print('OK')
            score +=1
            clicked = True   #クリック状態を管理して 一回だけ[OK]を表示
            #ターゲットを新しい位置に移動させる
            target_x = random.randint(target_radius,screen_width - target_radius)
            target_y = random.randint(target_radius, screen_height - target_radius)


       #マウスボタンが離されたらクリック状態を解除     
    elif event.type ==pygame.MOUSEBUTTONUP:
        clicked = False
    # ゲーム終了条件
    if score >= max_score and not game_over:
        print('Game Clear!!!')
        game_over = True
        game_over_time = pygame.time.get_ticks() #ゲーム終了時刻を保存

    #背景を作る
    screen.fill(background_color)

    #スコアをテキストして描画
    score_text = font.render("score: " + str(score), True, BLACK)
    screen.blit(score_text,(10,10)) #左上に描画
    #真ん中央のテキスト
    screen.blit(text, (screen_width//2 - text.get_width()//2, screen_height//2 - text.get_height()//2))
    #ターゲットを描く
    pygame.draw.circle(screen,target_color,(target_x,target_y),target_radius)  #円を描く関数 pygame.draw.circle(画面，色，(x座標,y座標),半径)

    #ゲーム終了メッセージ
    if score >=max_score:
        screen.fill(background_color)
        #クリアのテキストを表示
        clear_text = font.render('Game Clear!!!!!!!',True,BLACK)
        screen.blit(clear_text,(5,5))
        screen.blit(clear_text, (screen_width // 2 - clear_text.get_width() // 2, screen_height // 2))

        if pygame.time.get_ticks() - game_over_time > 5000: #5000ミリ秒後
            running = False
            

    #画面を更新する
    pygame.display.update()

#pygameを終了する
pygame.quit()
