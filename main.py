import pygame
from sys import exit
from constants import *
from entities import Player
from game_logic import create_map, move, move_player_x
from renderer import draw

# Initialize pygame
pygame.init()

# Set custom events after pygame.init()
INVINCIBLE_END = pygame.USEREVENT + 0
SHOOTING_END = pygame.USEREVENT + 1

window = pygame.display.set_mode((GAME_WIDTH, GAME_HEIGHT))
pygame.display.set_caption("Kenny Yip Coding - PyGame")
pygame.display.set_icon(Player().image)
clock = pygame.time.Clock()
pygame.font.init()

# Load font
try:
    game_font = pygame.font.Font("./megaman-game-font.otf", 24)
except:
    game_font = pygame.font.SysFont("Arial", 24)

# Game state
game_over = False
player = Player()
tiles, background_tiles, metalls, bladers, spikes = create_map()
metall_bullets = []
items = []

def reset_game():
    global player, metalls, metall_bullets, tiles, background_tiles, items, spikes, bladers, game_over
    player = Player()
    tiles, background_tiles, metalls, bladers, spikes = create_map()
    metall_bullets = []
    items = []
    game_over = False

# Main game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        
        if event.type == INVINCIBLE_END:
            player.invincible = False
        elif event.type == SHOOTING_END:
            player.shooting = False

    keys = pygame.key.get_pressed()
    if (keys[pygame.K_RETURN] or keys[pygame.K_KP_ENTER]) and game_over:
        reset_game()

    if (keys[pygame.K_UP] or keys[pygame.K_w]) and not player.jumping:
        player.velocity_y = PLAYER_VELOCITY_Y
        player.jumping = True

    if keys[pygame.K_LEFT] or keys[pygame.K_a] or keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        player.walking = True
    else:
        player.walking = False

    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        move_player_x(PLAYER_VELOCITY_X, player, background_tiles, tiles, metalls, metall_bullets, items, spikes, bladers)
        player.direction = "left"

    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        move_player_x(-PLAYER_VELOCITY_X, player, background_tiles, tiles, metalls, metall_bullets, items, spikes, bladers)
        player.direction = "right"
    
    if keys[pygame.K_x] or keys[pygame.K_SPACE]:
        player.set_shooting(SHOOTING_END)

    if not game_over:
        game_over = move(player, tiles, background_tiles, metalls, metall_bullets, items, spikes, bladers, INVINCIBLE_END, SHOOTING_END)
        draw(window, player, tiles, background_tiles, metalls, metall_bullets, items, spikes, bladers, game_over, game_font)
        pygame.display.update()
        clock.tick(60) #60 frames per second (fps)
