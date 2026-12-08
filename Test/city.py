import random
import math
import pygame

# Инициализация и настройки окна (180x183 с увеличением в 4 раза)
WIDTH, HEIGHT = 180, 183
SCALE = 4
pygame.init()
screen = pygame.display.set_mode((WIDTH * SCALE, HEIGHT * SCALE))
pygame.display.set_caption("London Pixel Scene")
canvas = pygame.Surface((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# Палитра цветов
SKY_TOP = (18, 23, 41)        # #121729
SKY_BOT = (217, 154, 124)     # #d99a7c
STONE = (138, 129, 153)       # #8a8199
STONE_DARK = (98, 91, 112)
GOLD = (214, 180, 116)        # #d6b474
BUS_RED = (212, 32, 28)       # #d4201c
SILHOUETTE = (28, 26, 42)
SILHOUETTE_BG = (52, 46, 68)
WINDOW_GLOW = (255, 225, 130)

# 1. Предварительная генерация неба с дизерингом (dither=4)
sky_surf = pygame.Surface((WIDTH, 122))
bayer = (
    ( 0,  8,  2, 10),
    (12,  4, 14,  6),
    ( 3, 11,  1,  9),
    (15,  7, 13,  5)
)



for y in range(122):
    t = y / 122.0
    for x in range(WIDTH):
        threshold = (bayer[y % 4][x % 4] / 16.0 - 0.5) * 0.12
        tc = max(0.0, min(1.0, t + threshold))
        r = int(SKY_TOP[0] + (SKY_BOT[0] - SKY_TOP[0]) * tc)
        g = int(SKY_TOP[1] + (SKY_BOT[1] - SKY_TOP[1]) * tc)
        b = int(SKY_TOP[2] + (SKY_BOT[2] - SKY_TOP[2]) * tc)
        sky_surf.set_at((x, y), (r, g, b))

# 2. Генерация заднего плана города (seed=1666)
random.seed(1666)
buildings = []
bx = 0
while bx < WIDTH:
    bw = random.randint(8, 18)
    bh = random.randint(15, 42)
    buildings.append((bx, 122 - bh, bw, bh))
    bx += bw - 2

# 3. Генерация горящих окон (windows=0.45)
windows = []
for x in range(122, 178, 4):
    for y in range(96, 120, 4):
        if random.random() < 0.45:
            windows.append((x, y))

# 4. Инициализация частиц дождя (rain=280)
rain_drops = [
    [random.uniform(0, WIDTH), random.uniform(0, HEIGHT), random.uniform(2.5, 4.5)]
    for _ in range(280)
]

bus_x = -25.0
wheel_angle = 0.0

def draw_scene(surface, dt):
    global bus_x, wheel_angle

    # Небо
    surface.blit(sky_surf, (0, 0))

    # Силуэты города на фоне
    for b in buildings:
        pygame.draw.rect(surface, SILHOUETTE_BG, b)

    # Дымка / туман на горизонте (haze=0.6)
    haze = pygame.Surface((WIDTH, 35), pygame.SRCALPHA)
    haze.fill((217, 154, 124, 90))
    surface.blit(haze, (0, 87))

    # Колесо обозрения London Eye (x=32, y=70, r=28, pods=32)
    wx, wy, wr = 32, 70, 28
    wheel_angle += dt * 0.25
    pygame.draw.circle(surface, SILHOUETTE, (wx, wy), wr, 1)
    pygame.draw.circle(surface, SILHOUETTE, (wx, wy), wr - 3, 1)

    # Опора колеса
    pygame.draw.line(surface, SILHOUETTE, (wx, wy), (wx - 12, 122), 2)
    pygame.draw.line(surface, SILHOUETTE, (wx, wy), (wx + 12, 122), 2)

    # Спицы и капсулы
    for i in range(32):
        ang = wheel_angle + (2 * math.pi * i / 32)
        px = wx + math.cos(ang) * wr
        py = wy + math.sin(ang) * wr
        if i % 2 == 0:
            pygame.draw.line(surface, SILHOUETTE, (wx, wy), (px, py), 1)
        pygame.draw.rect(surface, STONE, (int(px) - 1, int(py) - 1, 3, 2))

    # Тауэрский мост: две башни (x=78 и x=102, top=70)
    for tx in (78, 102):
        pygame.draw.rect(surface, STONE, (tx - 5, 70, 10, 52))
        pygame.draw.rect(surface, STONE_DARK, (tx - 5, 70, 3, 52))
        # Остроконечная крыша
        pygame.draw.polygon(surface, SILHOUETTE, [(tx - 6, 70), (tx + 5, 70), (tx, 58)])
        pygame.draw.line(surface, GOLD, (tx, 54), (tx, 58), 1)

    # Пешеходная галерея между башнями (y=86)
    pygame.draw.rect(surface, STONE, (78, 84, 24, 4))
    pygame.draw.line(surface, STONE_DARK, (78, 86), (102, 86), 1)

    # Ванты моста
    pygame.draw.line(surface, STONE, (55, 122), (73, 86), 1)
    pygame.draw.line(surface, STONE, (107, 86), (125, 122), 1)

    # Вестминстерский дворец (x0=120, x1=180)
    pygame.draw.rect(surface, SILHOUETTE, (120, 92, 60, 30))
    for sx in range(122, 180, 6):
        pygame.draw.line(surface, SILHOUETTE, (sx, 87), (sx, 92), 1)

    # Башня Биг-Бен (x=150, top=33)
    pygame.draw.rect(surface, SILHOUETTE, (144, 48, 12, 74))
    pygame.draw.polygon(surface, SILHOUETTE, [(143, 48), (156, 48), (150, 33)])
    pygame.draw.line(surface, GOLD, (150, 28), (150, 33), 1)

    # Циферблат
    pygame.draw.rect(surface, GOLD, (146, 53, 8, 8))
    pygame.draw.rect(surface, (255, 250, 220), (147, 54, 6, 6))
    pygame.draw.line(surface, SILHOUETTE, (150, 57), (150, 54), 1)
    pygame.draw.line(surface, SILHOUETTE, (150, 57), (152, 57), 1)

    # Светящиеся окна (glow=True)
    for wx_pos, wy_pos in windows:
        surface.set_at((wx_pos, wy_pos), WINDOW_GLOW)

    # Отражение в реке Темзе (y=122, mirror=True)
    river_top = 122
    river_h = HEIGHT - river_top
    reflection = pygame.transform.flip(
        surface.subsurface((0, river_top - river_h, WIDTH, river_h)), False, True
    )

    # Рябь на воде
    for ry in range(river_h):
        shift = int(math.sin(ry * 0.4 + pygame.time.get_ticks() * 0.005) * 2)
        surface.blit(reflection, (shift, river_top + ry), (0, ry, WIDTH, 1))

    # Затемнение воды
    water_tint = pygame.Surface((WIDTH, river_h), pygame.SRCALPHA)
    water_tint.fill((15, 22, 42, 110))
    surface.blit(water_tint, (0, river_top))

    # Передний мост (y=128, arches=5, lamps=5)
    pygame.draw.rect(surface, SILHOUETTE, (0, 126, WIDTH, 12))
    for i in range(5):
        ax = 18 + i * 36
        pygame.draw.circle(surface, (22, 28, 48), (ax, 138), 11)
        # Фонари на мосту
        lx = 10 + i * 40
        pygame.draw.line(surface, SILHOUETTE, (lx, 122), (lx, 126), 1)
        surface.set_at((lx, 121), WINDOW_GLOW)

    # Красный двухэтажный автобус (speed=22)
    bus_x += 22 * dt
    if bus_x > WIDTH + 10:
        bus_x = -25.0
    bx_int = int(bus_x)
    pygame.draw.rect(surface, BUS_RED, (bx_int, 117, 18, 9))
    pygame.draw.rect(surface, WINDOW_GLOW, (bx_int + 2, 118, 14, 2))
    pygame.draw.rect(surface, WINDOW_GLOW, (bx_int + 2, 122, 11, 2))
    pygame.draw.circle(surface, (15, 15, 20), (bx_int + 4, 126), 2)
    pygame.draw.circle(surface, (15, 15, 20), (bx_int + 14, 126), 2)

    # Лёгкий туман поверх сцены (fog=0.35)
    fog = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    fog.fill((190, 185, 205, 35))
    surface.blit(fog, (0, 0))

    # Дождь (rain=280)
    for drop in rain_drops:
        drop[0] -= drop[2] * 0.35
        drop[1] += drop[2]
        if drop[1] > HEIGHT:
            drop[1] = 0
            drop[0] = random.uniform(0, WIDTH + 20)
        pygame.draw.line(
            surface,
            (185, 200, 225),
            (int(drop[0]), int(drop[1])),
            (int(drop[0] - 1), int(drop[1] + 2)),
            1,
        )

# Главный цикл программы (fps=30)
running = True
while running:
    dt = clock.tick(30) / 1000.0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    draw_scene(canvas, dt)
    scaled_surf = pygame.transform.scale(canvas, (WIDTH * SCALE, HEIGHT * SCALE))
    screen.blit(scaled_surf, (0, 0))
    pygame.display.flip()

pygame.quit()
