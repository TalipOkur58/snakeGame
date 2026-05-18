import pygame
import time
import random

pygame.init()

# Renkler
white = (255, 255, 255)
yellow = (255, 255, 102)
black = (0, 0, 0)
red = (213, 50, 80)
green = (0, 255, 0)

# Ekran
width = 1200
height = 800

dis = pygame.display.set_mode((width, height))
pygame.display.set_caption('yılan oyunu')

clock = pygame.time.Clock()

snake_block = 10
snake_speed = 15

font_style = pygame.font.SysFont(None, 30)


def show_score(score_value):
    value = font_style.render("Skor: " + str(score_value), True, yellow)
    dis.blit(value, [10, 10])


def show_time(elapsed):
    value = font_style.render("Süre: " + str(elapsed) + " sn", True, yellow)
    dis.blit(value, [width - 150, 10])


def snake(snake_block, snake_list):
    for x in snake_list:
        pygame.draw.rect(dis, green, [x[0], x[1], snake_block, snake_block])


def message(msg, color):
    mesg = font_style.render(msg, True, color)
    dis.blit(mesg, [width / 6, height / 3])


def gameLoop():
    game_over = False
    game_close = False

    x = width / 2
    y = height / 2

    # 🔥 Yem patlama (görsel parçacıklar)
    # Her parçacık: [px, py, vx, vy, life, size, color]
    particles = []
    particle_colors = [
        (255, 120, 60),
        (255, 80, 30),
        (255, 180, 80),
        (230, 60, 20),
    ]


    x_change = 0
    y_change = 0

    snake_list = []
    snake_length = 1

    foodx = round(random.randrange(0, width - snake_block) / 10.0) * 10.0
    foody = round(random.randrange(0, height - snake_block) / 10.0) * 10.0

    start_time = pygame.time.get_ticks()

    speed = snake_speed

    max_score = 0

    while not game_over:


        while game_close:
            dis.fill(black)
            message("Kaybettin! C: Tekrar Q: Çık", red)
            show_score(snake_length - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        gameLoop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x_change = -snake_block
                    y_change = 0
                elif event.key == pygame.K_RIGHT:
                    x_change = snake_block
                    y_change = 0
                elif event.key == pygame.K_UP:
                    y_change = -snake_block
                    x_change = 0
                elif event.key == pygame.K_DOWN:
                    y_change = snake_block
                    x_change = 0

        if x >= width or x < 0 or y >= height or y < 0:
            game_close = True

        x += x_change
        y += y_change

        dis.fill(black)
        pygame.draw.rect(dis, red, [foodx, foody, snake_block, snake_block])

        snake_head = []
        snake_head.append(x)
        snake_head.append(y)
        snake_list.append(snake_head)

        if len(snake_list) > snake_length:
            del snake_list[0]

        for block in snake_list[:-1]:
            if block == snake_head:
                game_close = True

        snake(snake_block, snake_list)

        # Yem yeme
        if x == foodx and y == foody:
            # Yem koordinatlarını yenile
            foodx = round(random.randrange(0, width - snake_block) / 10.0) * 10.0
            foody = round(random.randrange(0, height - snake_block) / 10.0) * 10.0
            snake_length += 1

            # 🔥 hız artışı
            speed += 0.5

            # 🎉 Görsel patlama efekti (küçük daire parçacık)
            # px,py merkez: mevcut baş pozisyonu
            cx, cy = x, y
            for _ in range(22):
                angle = random.uniform(0, 6.28318)
                power = random.uniform(2.0, 7.0)
                vx = power * random.uniform(-1, 1)
                vy = power * random.uniform(-1, 1)
                life = random.randint(12, 24)  # frame ömrü
                size = random.randint(3, 7)
                color = random.choice(particle_colors)
                particles.append([cx, cy, vx, vy, life, size, color])

        # Parçacıkları güncelle + çiz
        for p in particles[:]:
            p[0] += p[2]
            p[1] += p[3]
            p[2] *= 0.92
            p[3] *= 0.92
            p[4] -= 1

            if p[4] <= 0:
                particles.remove(p)
                continue

            # alfa yok, ama boyut ve solmayı simüle etmek için rengi biraz koyulaştırıyoruz
            fade = max(0, min(255, int(255 * (p[4] / 24))))
            c = p[5]
            col = (p[6][0] * fade // 255, p[6][1] * fade // 255, p[6][2] * fade // 255)
            pygame.draw.circle(dis, col, (int(p[0]), int(p[1])), c)

        # ⏱️ süre
        elapsed_time = (pygame.time.get_ticks() - start_time) // 1000


        # Skor + rekor
        current_score = snake_length - 1
        if current_score > max_score:
            max_score = current_score

        show_score(current_score)
        # Reki üstüne ek yazı
        rek = font_style.render("Rekor: " + str(max_score), True, white)
        dis.blit(rek, [10, 40])
        show_time(elapsed_time)


        pygame.display.update()
        clock.tick(speed)

    pygame.quit()
    quit()


gameLoop()