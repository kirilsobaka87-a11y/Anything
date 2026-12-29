import pygame

width, height = 1366, 768

class Sprite(pygame.sprite.Sprite):
    def __init__(self, image_path, x, y, speed,size):
        super().__init__()
        self.image = pygame.transform.scale(pygame.image.load(image_path), size)
        self.rect: pygame.Rect = self.image.get_rect()
        self.rect.y = y
        self.rect.x = x
        self.speed = speed
    def draw(self, surface):
        surface.blit(self.image, self.rect)
    # def reset(self, surface):

class Labirint(Sprite):
    def __init__(self, image_path, x, y, speed,size):
        super().__init__(image_path, x, y, speed,size)
        self.walls = [
    "00111111111111111",
    "00001000001000001",
    "10101011101011101",
    "10100010000010001",
    "10111110111110111",
    "10000000100000001",
    "10111011101111101",
    "10001000001000101",
    "10100011111010000",
    "11111111111111111"
]

        self.walls_group = pygame.sprite.Group()
        self.setup()
    def setup(self):
        for index_row,row in enumerate(self.walls):
            for index_col,cell in enumerate(row):
                if cell == '1':
                    x = index_col * self.rect.width
                    y = index_row * self.rect.height
                    wall = Wall(x,y,(self.rect.width,self.rect.height),self.image)
                    self.walls_group.add(wall)

    def draw(self,surface):
        self.walls_group.draw(surface)

class Player1(Sprite):
    def update(self):
        pressed_keys = pygame.key.get_pressed()
        if pressed_keys[pygame.K_a] and self.rect.left >= 0:
            self.rect.x -= self.speed
        if pressed_keys[pygame.K_d] and self.rect.right <= width:
            self.rect.x += self.speed
        if pressed_keys[pygame.K_w] and self.rect.top >= 0:
            self.rect.y -= self.speed
        if pressed_keys[pygame.K_s] and self.rect.bottom <= height:
            self.rect.y += self.speed
    def check_collide(self):
        if pygame.sprite.spritecollide(player1, maze.walls_group,dokill=False):
            self.reset()
    def reset(self):
        self.rect.topleft = 0,0

class Wall(pygame.sprite.Sprite):
    def __init__(self, x, y, size, image):
        super().__init__()
        self.image = pygame.transform.scale(image, size)
        self.rect = self.image.get_rect(topleft=(x, y))

class Enemy(Sprite):
    def __init__(self, image_path, x, y, speed,size):
        super().__init__(image_path, x, y, speed,size)




window = pygame.display.set_mode((width, height))
pygame.display.set_caption('Лабиринт')
clock = pygame.time.Clock()

background = pygame.transform.scale(pygame.image.load('fon.png'), (1366, 768))
player1 = Player1('playerSprite.png', 0, 0, 1,(70,70))
maze = Labirint('Wall.webp',0,0,0,(80,80))
chest = Sprite('winsprite.png',1290,640,0,(80,80))




game = True
while game:
    clock.tick(60)
    # 5.1. Обработка событий (закрытие окна)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False

    # 5.2. Игровая логика (управление с клавиатуры, проверка столкновений)
    player1.update()
    player1.check_collide()
    #if player1.rect.colliderect(player2.rect):
    # 5.3. Отрисовка объектов на экране
    window.blit(background, (0, 0))
    player1.draw(window)
    maze.draw(window)
    chest.draw(window)
    # 5.4. Обновление экрана и фиксация FPS
    pygame.display.update()