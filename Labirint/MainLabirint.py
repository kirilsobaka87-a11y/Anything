import pygame

width, height = 1366, 768


class Sprite(pygame.sprite.Sprite):
    def __init__(self, image_path, x, y, speed, size):
        super().__init__()

        if isinstance(image_path, str):
            image = pygame.image.load(image_path)
        else:
            image = image_path

        self.image = pygame.transform.scale(image, size)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.speed = speed

    def draw(self, surface):
        surface.blit(self.image, self.rect)


class Labirint(Sprite):
    def __init__(self, image_path, x, y, speed, size):
        super().__init__(image_path, x, y, speed, size)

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
        for row_index, row in enumerate(self.walls):
            for col_index, cell in enumerate(row):
                if cell == '1':
                    x = col_index * self.rect.width
                    y = row_index * self.rect.height

                    wall = Sprite(
                        self.image,
                        x, y, 0,
                        (self.rect.width, self.rect.height)
                    )
                    self.walls_group.add(wall)

    def draw(self, surface):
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
        if pygame.sprite.spritecollide(self, maze.walls_group, False):
            self.reset()

    def reset(self):
        self.rect.topleft = (0, 0)


class Enemy(Sprite):
    def __init__(self, image_path, start_pos, end_pos, speed, size):
        super().__init__(image_path, *start_pos, speed, size)
        #super().__init__(image_path, start_pos[0],start_pos[1], speed, size)
        self.start_pos = start_pos
        self.end_pos = end_pos
        self.target = end_pos

    def update(self):
        if self.rect.x < self.target[0]:
            self.rect.x += self.speed
        elif self.rect.x > self.target[0]:
            self.rect.x -= self.speed

        if self.rect.y < self.target[1]:
            self.rect.y += self.speed
        elif self.rect.y > self.target[1]:
            self.rect.y -= self.speed

        if self.rect.topleft == self.target:
            if self.target == self.start_pos:
                self.target = self.end_pos
            else:
                self.target = self.start_pos
window = pygame.display.set_mode((width, height))
pygame.display.set_caption('Лабиринт')
clock = pygame.time.Clock()

background = pygame.transform.scale(pygame.image.load('fon.png'), (1366, 768))
player1 = Player1('playerSprite.png', 0, 0, 1,(70,70))
maze = Labirint('Wall.webp',0,0,0,(80,80))
chest = Sprite('winsprite.png',1290,640,0,(80,80))
#enemy = Enemy('Enemy.png',(0, 0),(100,100),2,(70,70))
enemy = Enemy('Enemy.png',(0, 0),(100,100),2,(70,70))


game = True
while game:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False

    enemy.update()
    player1.update()
    player1.check_collide()

    window.blit(background, (0, 0))
    player1.draw(window)
    maze.draw(window)
    chest.draw(window)
    enemy.draw(window)


    pygame.display.update()