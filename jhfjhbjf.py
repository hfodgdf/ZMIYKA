import pygame 
import random

pygame.init()
w, h = 400, 400
win = pygame.display.set_mode((w, h))
clock = pygame.time.Clock()

score = 0
font = pygame.font.SysFont('Arial', 24)

x = w // 2
y = h // 2
vx, vy = 10,0
snake = [(x, y)]
length = 3

fx = random.randrange(0, w, 10)
fy = random.randrange(0, h, 10)

run = True
while run:
    pygame.time.delay(72)
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            run = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_a] and vx == 0:
        vx, vy = -10,0
    if keys[pygame.K_d] and vx == 0:
        vx, vy = 10, 0
    if keys[pygame.K_w] and vy == 0:
        vx, vy = 0, -10
    if keys[pygame.K_s] and vy == 0:
        vx, vy = 0,10

    x += vx
    y += vy

    if x < 0 or x>= w or y < 0 or y >= h:
        run = False
        
    snake.append((x, y))
    if len(snake) > length:
        snake.pop(0)

    if x == fx and y == fy:
        fx = random.randrange(0, w, 10)
        fy = random.randrange(0, h, 10)
        length += 1
        score += 1

    for s in snake[:-1]:
        if s == (x, y):
            run = False

    win.fill((0,0,0))
    for s in snake:
        pygame.draw.rect(win, (255, 105, 180), (s[0], s[1], 10, 10))
    pygame.draw.rect(win, (255, 0, 0),(fx, fy, 10, 10))
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    win.blit(score_text, (10, 10))
    pygame.display.update()