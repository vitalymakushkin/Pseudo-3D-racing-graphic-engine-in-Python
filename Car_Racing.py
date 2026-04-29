# Python 3.11.0
import pygame
import math

WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 600
LINE_LENGTH = 35
MAX = 6000
VIEW_DEPTH = 250
DIVIDE = 4

WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREY = (100, 100, 100)
SKY = (100, 200, 255)
SUN = (255, 255, 0)
GREEN = (0, 150, 0)

pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Автогонки (Car racing in Pseudo 3D)")
background_track = pygame.mixer.Sound("music.ogg")
icon = pygame.image.load("icon.ico").convert_alpha()
car = pygame.image.load("car.bmp").convert_alpha()
font = pygame.font.SysFont('Tahoma', 24)
car.set_colorkey((255, 0, 255))
pygame.display.set_icon(icon)

Rules_r = "Управление - стрелки клавиатуры"
Rules_e = "Use arrow keys to move"

start_game = 0
TRACK = [[0 for j in range(3)] for i in range(MAX)]
ANGLE = [0 for i in range(MAX)]
Pi = 3.1415926535
Alpha = 0
SinAlpha = 0
CosAlpha = 0
Px = 0
Py = 0
Zx = 0
Zy = 0
StartX = 0
StartY = 0
PLAYER_SHIFT_X = 0
player_pos = 1
finish_pos = 0
Start = 0
acceleration = 0
velocity = 0

def LOAD_TRACK():
    global finish_pos
    num = 0
    get_angle = 0
    txt = open("track.txt", "r", encoding='utf-8')
    while True:
        get_angle = 0
        value = txt.readline()
        if value[0] == 'e':
            break

        TRACK[num][0] = 100 * (ord(value[0]) - ord('0'))
        TRACK[num][0] = TRACK[num][0] + 10 * (ord(value[1]) - ord('0'))
        TRACK[num][0] = TRACK[num][0] + ord(value[2]) - ord('0')
        TRACK[num][1] = 100 * (ord(value[4]) - ord('0'))
        TRACK[num][1] = TRACK[num][1] + 10 * (ord(value[5]) - ord('0'))
        TRACK[num][1] = TRACK[num][1] + ord(value[6]) - ord('0')
        TRACK[num][2] = ord(value[8]) - ord('0')
        get_angle = ord(value[10]) - ord('0')
        get_angle = get_angle + 0.1 * (ord(value[12]) - ord('0'))
        get_angle = get_angle + 0.01 * (ord(value[13]) - ord('0'))

        ANGLE[num] = get_angle
        num += 1

    txt.close()
    
    finish_pos = num

def DRAW_TRACK():
    global Px, Py, Zx, Zy, Alpha, SinAlpha, CosAlpha
    window.fill(WHITE)

    pygame.draw.rect(window, SKY, (0, 0, WINDOW_WIDTH, WINDOW_HEIGHT - 250))
    pygame.draw.circle(window, SUN, (int(Alpha * 1000) - 3960, 90), 40)
    pygame.draw.rect(window, GREEN, (0, WINDOW_HEIGHT - 250, WINDOW_WIDTH, WINDOW_HEIGHT))

    # рисуем трассу
    for i in range (0, MAX - 10, 3):
        if TRACK[i][0] == 999 and TRACK[i][1] == 999:
            break
        if TRACK[i + 1][0] == 999 and TRACK[i + 1][1] == 999:
            break
        if TRACK[i + 2][0] == 999 and TRACK[i + 2][1] == 999:
            break
        window.set_at((int(TRACK[i][0] / DIVIDE), int(TRACK[i][1] / DIVIDE)), WHITE)

    Px = TRACK[player_pos][0]
    Py = TRACK[player_pos][1]

    Zx = TRACK[player_pos + VIEW_DEPTH][0]
    Zy = TRACK[player_pos + VIEW_DEPTH][1]
    Alpha = ANGLE[player_pos]

    pygame.draw.circle(window, RED, (int(Px / DIVIDE), int(Py / DIVIDE)), 10)

    SinAlpha = math.sin(Alpha)
    CosAlpha = math.cos(Alpha)
    text1 = font.render(Rules_r, True, WHITE)
    window.blit(text1, (300, 10))
    text1 = font.render(Rules_e, True, WHITE)
    window.blit(text1, (300, 35))
    
    # отрисовка впередиидущих сегментов
    z = 0
    delta = 0
    line_to_set = 0
    length1 = 0
    length2 = 0
    length3 = 0
    shift_x = 0
    const1 = 52000
    const2 = 270
    count = 0
    XX = 0
    YY = 0
                     
    delta_x = 0
    ddx = 0
    dx = 0
    delta_shift_x = 0
    deltaAngle = 0
    const3 = 0.0023

    for i in range (0, VIEW_DEPTH):

        z = player_pos + int((const1 / (const2 - i)) / 10) - 20
        deltaAngle = ANGLE[z] - ANGLE[z + 1]
        if deltaAngle > 0:
            ddx = const3 * (z - player_pos)
        if deltaAngle < 0:
            ddx = - const3 * (z - player_pos)
        if deltaAngle == 0:
            ddx = 0
        dx = dx + ddx
        delta_shift_x = delta_shift_x + dx

        delta = int(delta_x)
        shift_x = int(delta_shift_x)
        line_to_set = TRACK[z][2]
        XX = delta + shift_x - PLAYER_SHIFT_X
        YY = WINDOW_HEIGHT - count - 1
        length1 = WINDOW_WIDTH - delta * 2
        length2 = int(length1 / 15) # сегмент поворота
        length3 = int(length1 / 30) # сегмент прямой

        if line_to_set < 2:
            pygame.draw.line(window, GREY, (XX + length3, YY), (XX + length1 - length3, YY))
            pygame.draw.line(window, WHITE, (XX + length2 - length3, YY), (XX + length2, YY))
            pygame.draw.line(window, WHITE, (XX + length1 - length2, YY), (XX + length1 - length2 + length3, YY))
            if line_to_set == 1:
                pygame.draw.line(window, WHITE, (XX + int(length1 / 2 - length3 / 2), YY), (XX + int(length1 / 2 + length3 / 2), YY))
        if line_to_set >= 2:
            pygame.draw.line(window, GREY, (XX, YY), (XX + length1, YY))
            if line_to_set == 2:
                pygame.draw.line(window, WHITE, (XX, YY), (XX + length2, YY))
                pygame.draw.line(window, WHITE, (XX + length1 - length2, YY), (XX + length1, YY))
            if line_to_set == 3:
                pygame.draw.line(window, WHITE, (XX + int(length1 / 2 - length3 / 2), YY), (XX + int(length1 / 2 + length3 / 2), YY))
                pygame.draw.line(window, RED, (XX, YY), (XX + length2, YY))
                pygame.draw.line(window, RED, (XX + length1 - length2, YY), (XX + length1, YY))
        delta_x += 1.96
        count += 1
        
    # рисуем автомобиль
    window.blit(car, (WINDOW_WIDTH / 2 - 135, WINDOW_HEIGHT - 140))
     
def TIMER_TICK():
    global velocity, player_pos
    if acceleration == 0:
        velocity -= 0.05
    if acceleration == 1:
        velocity += 0.10
    if acceleration == -2:
        velocity -= 0.3
    if velocity <= 0 and acceleration == 0:
        velocity = 0
    if velocity <= -5 and acceleration == -2:
        velocity = -5
    if velocity > 60:
        velocity = 60
    player_pos = player_pos + int(velocity)
    if player_pos > finish_pos:
        player_pos = player_pos - finish_pos
    if player_pos < 0:
        player_pos = finish_pos - player_pos
	    
def main():
    global start_game, acceleration, PLAYER_SHIFT_X
    run = True
    
    if start_game == 0:
        LOAD_TRACK()
        background_track.play(-1)
        clock = pygame.time.Clock()
        start_game = 1

    while run:
        DRAW_TRACK()
        pygame.display.update()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            elif event.type == pygame.KEYDOWN:                    
                if event.key == pygame.K_ESCAPE:
                    run = False
                if event.key == pygame.K_UP:
                        acceleration = 1
                if event.key == pygame.K_DOWN:
                        acceleration = -2
                if event.key == pygame.K_RIGHT:
                        PLAYER_SHIFT_X += 10
                if event.key == pygame.K_LEFT:
                        PLAYER_SHIFT_X -= 10
            elif event.type == pygame.KEYUP:                    
                if event.key == pygame.K_UP:
                    acceleration = 0
                if event.key == pygame.K_DOWN:
                    acceleration = 0
                   
        clock.tick(20)
        TIMER_TICK()
        
    pygame.quit()

if __name__ == "__main__":
    main()
