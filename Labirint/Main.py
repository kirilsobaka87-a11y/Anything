import pygame
width, height = 700, 500
# 2. Описание классов

class Sprite(pygame.sprite.Sprite):
    def __init__(self, image_path, x, y, speed,size):
        super().__init__()
        #свойства
        self.image = pygame.transform.scale(pygame.image.load(image_path),size)
        self.rect:pygame.Rect = self.image.get_rect()
        self.rect.y = y
        self.rect.x = x
        self.speed = speed

    def draw(self,surface):
        surface.blit(self.image,self.rect)
    #def reset(self, surface):

class Player1(Sprite):
    def update(self):
        pressed_keys = pygame.key.get_pressed()
        if pressed_keys[pygame.K_a] and self.rect.left >= 0:
            self.rect.x -= 10
        if pressed_keys[pygame.K_d] and self.rect.right <= width:
            self.rect.x += 10
        if pressed_keys[pygame.K_w] and self.rect.top >= 0:
            self.rect.y -= 10
        if pressed_keys[pygame.K_s] and self.rect.bottom <= height:
            self.rect.y += 10

class Player2(Sprite):
    def update(self):
        pressed_keys = pygame.key.get_pressed()
        if pressed_keys[pygame.K_LEFT] and self.rect.left >= 0:
            self.rect.x -= 10
        if pressed_keys[pygame.K_RIGHT] and self.rect.right <= width:
            self.rect.x += 10
        if pressed_keys[pygame.K_UP] and self.rect.top >= 0:
            self.rect.y -= 10
        if pressed_keys[pygame.K_DOWN] and self.rect.bottom <= height:
            self.rect.y += 10

# 3. Создание и настройка игрового окна
window = pygame.display.set_mode((width, height))
pygame.display.set_caption('Догонялки')
clock = pygame.time.Clock()

# 4. Загрузка картинок и создание объектов (фон, два персонажа)
background = pygame.transform.scale(pygame.image.load('fon.png'), (700, 500))
player1 = Player1('playerSprite.png', 100, 200, 5,(70,70))
player2 = Player2('BaldiAngry.webp', 300, 300, 5,(70,70))

# 5. Игровой цикл
game = True
while game:
    clock.tick(60)
    # 5.1. Обработка событий (закрытие окна)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False

    # 5.2. Игровая логика (управление с клавиатуры, проверка столкновений)
    player1.update()
    player2.update()
    if player1.rect.colliderect(player2.rect):
        print('123')
    # 5.3. Отрисовка объектов на экране
    window.blit(background, (0, 0))
    player1.draw(window)
    player2.draw(window)

    # 5.4. Обновление экрана и фиксация FPS
    pygame.display.update()

