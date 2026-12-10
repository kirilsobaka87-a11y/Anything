# 1. Подключение библиотек
import pygame


# 2. Описание классов
class Sprite(pygame.sprite.Sprite):
    pass
    #def __init__(self, image_path, x, y, speed):


    #def reset(self, surface):



# 3. Создание и настройка игрового окна
window = pygame.display.set_mode((700, 500))
pygame.display.set_caption('Догонялки')
clock = pygame.time.Clock()

# 4. Загрузка картинок и создание объектов (фон, два персонажа)
# background = pygame.transform.scale(pygame.image.load('background.png'), (700, 500))
# player1 = Sprite('sprite1.png', 100, 200, 5)
# player2 = Sprite('sprite2.png', 300, 300, 5)

# 5. Игровой цикл
game = True
while game:
    clock.tick(60)
    # 5.1. Обработка событий (закрытие окна)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False

    # 5.2. Игровая логика (управление с клавиатуры, проверка столкновений)

    # 5.3. Отрисовка объектов на экране
    # window.blit(background, (0, 0))
    # player1.reset(window)
    # player2.reset(window)

    # 5.4. Обновление экрана и фиксация FPS
    pygame.display.update()

