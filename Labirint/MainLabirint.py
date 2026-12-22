import pygame

width, height = 700, 500
#width, height = 1000, 700
class Sprite(pygame.sprite.Sprite):
    def __init__(self, image_path, x, y, speed,size):
        super().__init__()
        self.image = pygame.transform.scale(pygame.image.load(image_path), size)
        self.rect: pygame.Rect = self.image.get_rect()
        self.rect.y = y
        self.rect.x = x
        self.speed = speed

class Labirint(Sprite):
    def __init__(self, image_path, x, y, speed,size):
        super().__init__(image_path, x, y, speed,size)
        self.walls = ['101010101010',
                      "001011010"]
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
            self.rect.x -= 10
        if pressed_keys[pygame.K_d] and self.rect.right <= width:
            self.rect.x += 10
        if pressed_keys[pygame.K_w] and self.rect.top >= 0:
            self.rect.y -= 10
        if pressed_keys[pygame.K_s] and self.rect.bottom <= height:
            self.rect.y += 10

    def draw(self, surface):
        surface.blit(self.image, self.rect)
    # def reset(self, surface):
class Wall(pygame.sprite.Sprite):
    def __init__(self, x, y, size, image):
        super().__init__()
        self.image = pygame.transform.scale(image, size)
        self.rect = self.image.get_rect(topleft=(x, y))



window = pygame.display.set_mode((width, height))
pygame.display.set_caption('Лабиринт')
clock = pygame.time.Clock()

background = pygame.transform.scale(pygame.image.load('fon.png'), (700, 500))
player1 = Player1('playerSprite.png', 100, 200, 5,(70,70))
maze = Labirint('Wall.webp',0,0,0,(80,80))





game = True
while game:
    clock.tick(60)
    # 5.1. Обработка событий (закрытие окна)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False

    # 5.2. Игровая логика (управление с клавиатуры, проверка столкновений)
    player1.update()
    #if player1.rect.colliderect(player2.rect):
    # 5.3. Отрисовка объектов на экране
    window.blit(background, (0, 0))
    player1.draw(window)
    maze.draw(window)
    # 5.4. Обновление экрана и фиксация FPS
    pygame.display.update()