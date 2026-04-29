# Python 3.11.0
import pygame
import math

WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 1000
MAX = 10000
SEGMENT_LENGTH = 28
LINE_LENGTH = 25

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Автогонки, кодировка трассы (Track coding)")
font = pygame.font.SysFont('Tahoma', 16)

Player = "Игрок (Player)"
Map = "Карта трассы (Track map)"
TT1 = "Alpha =               rad"
TT2 = "Alpha = -            rad"
TT3 = "SinAlpha =   "
TT4 = "SinAlpha = -"
TT5 = "CosAlpha =   "
TT6 = "CosAlpha = -"
Rules1 = "Управление - стрелки клавиатуры (Use arrow keys to move)"
Rules2 = "Трасса сохранена в файл track.txt (Track saved in file track.txt)"

start_game = 0
TRACK = [[0 for j in range(3)] for i in range(MAX)]
ANGLE = [0 for i in range(MAX)]
Zx = 0
Zy = 0
acceleration = 0
velocity = 0

Pi = 3.1415926535
Pi10 = 0.3141592653
Alpha = 0 # Угол зрения отсчитывается в единицах Pi / 10
SinAlpha = 0
CosAlpha = 0
Px = 0
Py = 0
StartX = 0
StartY = 0
PLAYER_SHIFT_X = 0
player_pos = 1
finish_pos = 0
Start = 0
key_up_pressed = 0
key_down_pressed = 0

# Изначально трасса представляется крупными сегментами, в которых
# первое значение - количество сегментов,
# второе значение - поворот каждого сегмента вправо (положительное значение) или влево (отрицательное)
# чем больше цифра во втором значении - тем круче поворот
TRACK0 = [
    [ 10, 0 ],
    [ 3, 1 ],
    [ 5, 0 ],
    [ 2, -2 ],
    [ 2, 0 ],
    [ 6, 1 ],
    [ 8, 0 ],
    [ 2, 3 ],
    [ 10, 0 ],
    [ 3, -1 ],
    [ 5, 0 ],
    [ 2, -2 ],
    [ 3, 0 ],
    [ 6, -1 ],
    [ 4, 0 ],
    [ 3, 3 ],
    [ 8, 0 ],
    [ 6, 1 ],
    [ 15, 0 ],
    [ 1, 2 ],
    [ 15, 0 ],
    [ 3, 2 ],
    [ 1, -1 ],
    [ 1, 0 ]
]
TRACK1 = [0 for i in range(1000)]
TRACK2 = [0 for i in range(MAX)]
TRACK3 = [[0 for j in range(2)] for i in range(MAX)]
TRACK4 = [[0 for j in range(3)] for i in range(MAX)]
ANGLE = [0 for i in range(MAX)]

def TRACK_SAVING():
    i = 0
    txt = open("track.txt", "w", encoding='utf-8')

    for i in range (0, MAX):
        if TRACK4[i][0] == 999 and TRACK4[i][1] == 999:
            break
        
        if TRACK4[i][0] < 100 and TRACK4[i][0] > 9:
            txt.write("0")
        if TRACK4[i][0] < 10:
            txt.write("00")
        txt.write(str(TRACK4[i][0]))
        txt.write('-')
        
        if TRACK4[i][1] < 100 and TRACK4[i][1] > 9:
            txt.write("0")
        if TRACK4[i][1] < 10:
            txt.write("00")
        txt.write(str(TRACK4[i][1]))
        txt.write('-')
        
        txt.write(str(TRACK4[i][2]))
        txt.write('-')
        
        txt.write(str(int(ANGLE[i] * 10000) / 10000))
        txt.write('\n')

    txt.write('end\n')
    txt.close()

def DRAW_STATS():
        text1 = font.render(TT1, True, BLACK)
        window.blit(text1, (20, 910))
        text1 = font.render(str((int)(Alpha * 1000) / 1000), True, BLACK)
        window.blit(text1, (100, 910))

        text1 = font.render(TT3, True, BLACK)
        window.blit(text1, (250, 910))
        text1 = font.render(str((int)(SinAlpha * 1000) / 1000), True, BLACK)
        window.blit(text1, (350, 910))

        text1 = font.render(TT5, True, BLACK)
        window.blit(text1, (450, 910))
        text1 = font.render(str((int)(CosAlpha * 1000) / 1000), True, BLACK)
        window.blit(text1, (550, 910))

        text1 = font.render(Rules1, True, BLACK)
        window.blit(text1, (20, 940))
        text1 = font.render(Rules2, True, BLACK)
        window.blit(text1, (20, 970))

def main():
    global Alpha, Px, Py, Bx, By, SinAlpha, CosAlpha
    global start_game, player_pos, key_up_pressed, key_down_pressed
    
    clock = pygame.time.Clock()
    run = True
    
    i = 0
    j = 0
    Bx = 0
    By = 0
    count = 0
    divide_value = 0
    finish = 0
    value = 0
    XX = 0
    YY = 0
    DX = 0
    DY = 0

    if start_game == 0:
        Alpha = 5 * Pi10

	# рассчитываем трассу
        count = 0
        for i in range (0, 23):
            for j in range (0, TRACK0[i][0]):
                TRACK1[count] = TRACK0[i][1]
                count += 1

        TRACK1[count] = 9

        for i in range (0, 200):
            if TRACK1[i] == 9:
                break
            for j in range (0, SEGMENT_LENGTH):
                value = TRACK1[i] / SEGMENT_LENGTH
                TRACK2[i * SEGMENT_LENGTH + j] = value

        TRACK2[i * SEGMENT_LENGTH + j] = 999

        XX = 50
        YY = 700
        for i in range (0, MAX):
            if TRACK2[i] == 999:
                break
            Alpha = Alpha - TRACK2[i] * Pi10
            DX = math.cos(Alpha)
            DY = math.sin(Alpha)
            XX = XX + DX
            YY = YY - DY
            TRACK3[i][0] = XX
            TRACK3[i][1] = YY
            TRACK4[i][0] = int(XX);
            TRACK4[i][1] = int(YY);
            if Alpha >= 0:
                ANGLE[i] = Alpha
            if Alpha < 0:
                ANGLE[i] = 2 * Pi + Alpha

        TRACK4[i][0] = 999
        TRACK4[i][1] = 999
        finish_pos = i

        for i in range (1, MAX):
            if TRACK4[i][0] == 999 and TRACK4[i][1] == 999:
                break
            divide_value = i % SEGMENT_LENGTH
            if ANGLE[i - 1] == ANGLE[i]:                    # по краям - белая полоса
                if divide_value >= 0 and divide_value < 7:
                    TRACK4[i][2] = 0                        # центральной полосы нет
                if divide_value >= 7 and divide_value < 14:
                    TRACK4[i][2] = 1                        # центральная полоса есть
                if divide_value >= 14 and divide_value < 21:
                    TRACK4[i][2] = 0                        # центральной полосы нет
                if divide_value >= 21 and divide_value < 28:
                    TRACK4[i][2] = 1                        # центральная полоса есть

            if ANGLE[i - 1] != ANGLE[i]:                    # по краям - красно-белая чехарда
                if divide_value >= 0 and divide_value < 7:
                    TRACK4[i][2] = 2                        # по краям - белые квадраты, центральной полосы нет
                if divide_value >= 7 and divide_value < 14:
                    TRACK4[i][2] = 3                        # по краям - красные квадраты, центральная полоса есть
                if divide_value >= 14 and divide_value < 21:
                    TRACK4[i][2] = 2                        # по краям - белые квадраты, центральной полосы нет
                if divide_value >= 21 and divide_value < 28:
                    TRACK4[i][2] = 3                        # по краям - красные квадраты, центральная полоса есть

	# теперь сохраняем трассу в файл
        TRACK_SAVING()
        start_game = 1

    while run:
        if key_up_pressed == 1:
            if player_pos < finish_pos:
                player_pos += 5
            if player_pos >= finish_pos:
                player_pos = player_pos - finish_pos
        if key_down_pressed == 1:
            if player_pos >= 0:
                player_pos -= 5
            if player_pos < 0:
                player_pos = finish_pos + player_pos
                
        window.fill(WHITE)

	# рисуем трассу
        for i in range (0, MAX):
            if TRACK4[i][0] == 999 and TRACK4[i][1] == 999:
                break
            if TRACK4[i][2] == 0 or TRACK4[i][2] == 2:
                window.set_at((TRACK4[i][0], TRACK4[i][1]), RED)
            if TRACK4[i][2] == 1 or TRACK4[i][2] == 3:
                window.set_at((TRACK4[i][0], TRACK4[i][1]), BLUE)

        Px = TRACK4[player_pos][0]
        Py = TRACK4[player_pos][1]
        Alpha = ANGLE[player_pos]

	# положение игрока-гонщика
        Bx = Px + int(LINE_LENGTH * math.cos(Alpha))
        By = Py - int(LINE_LENGTH * math.sin(Alpha))
        pygame.draw.line(window, RED, (Px, Py), (Bx, By), 2)
        pygame.draw.circle(window, RED, (Px, Py), 10)

        text1 = font.render(Player, True, BLUE)
        window.blit(text1, (Px + 15, Py + 15))

        SinAlpha = math.sin(Alpha)
        CosAlpha = math.cos(Alpha)
        DRAW_STATS()
		
        pygame.display.update()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            elif event.type == pygame.KEYDOWN:                    
                if event.key == pygame.K_ESCAPE:
                    run = False
                if event.key == pygame.K_UP:
                    key_up_pressed = 1
                if event.key == pygame.K_DOWN:
                    key_down_pressed = 1
            elif event.type == pygame.KEYUP:                    
                if event.key == pygame.K_UP:
                    key_up_pressed = 0
                if event.key == pygame.K_DOWN:
                    key_down_pressed = 0
                  
        clock.tick(20)
        
    pygame.quit()

if __name__ == "__main__":
    main()
