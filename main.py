import pygame
from sys import exit
import os
import glob
from constants import *
from entities import Player
from game_logic import create_map, move, move_player_x
from renderer import draw
from tile_map import LEVELS

# Initialize pygame
pygame.init()

# Set custom events after pygame.init()
INVINCIBLE_END = pygame.USEREVENT + 0
SHOOTING_END = pygame.USEREVENT + 1

window = pygame.display.set_mode((GAME_WIDTH, GAME_HEIGHT))
pygame.display.set_caption("Megamen - PyGame")
pygame.display.set_icon(Player().image)
clock = pygame.time.Clock()
pygame.font.init()

# Load font
try:
    game_font = pygame.font.Font("./megaman-game-font.otf", 24)
except:
    game_font = pygame.font.SysFont("Arial", 24)

# Game / level state
game_over = False
player = Player()
current_level = 0
game_finished = False
metall_bullets = []
items = []

# compute level end threshold (will be updated by load_level)
LEVEL_END_X = len(LEVELS[current_level][0]) * TILE_SIZE

def load_level(idx):
    global tiles, background_tiles, metalls, bladers, spikes, metall_bullets, items, player, LEVEL_END_X, video_played, current_level
    current_level = idx
    metall_bullets = []
    items = []
    # build map from level data
    tiles, background_tiles, metalls, bladers, spikes = create_map(LEVELS[idx])
    # reset / position player
    player.x = TILE_SIZE * 2
    player.y = GAME_HEIGHT - TILE_SIZE * 3
    player.velocity_x = 0
    player.velocity_y = 0
    player.health = player.max_health
    player.bullets = []
    game_over = False
    video_played = False
    LEVEL_END_X = len(LEVELS[idx][0]) * TILE_SIZE

# load initial level
load_level(0)
# Video to play when finishing the level (use an existing video file path)
FINISH_VIDEO_PATH = os.path.join(os.path.dirname(__file__), "Background", "finish.mp4")
# Ensure the video is only launched once per finish
video_played = False
# Directory containing frame sequence for in-game playback (PNG/JPG frames)
FINISH_FRAMES_DIR = os.path.join(os.path.dirname(__file__), "Background", "finish_frames")

def reset_game():
    global player, metalls, metall_bullets, tiles, background_tiles, items, spikes, bladers, game_over
    player = Player()
    load_level(0)
    game_over = False
    global video_played
    video_played = False

def play_frame_sequence(surface, frame_dir, fps=24):
    """
    Play a sequence of image frames (PNG/JPG) from `frame_dir` inside the given pygame surface.
    Returns True if played (or skipped by user), False if no frames were found.

    To create frames from a video, you can use ffmpeg outside of Python:
      ffmpeg -i finish.mp4 -vf scale=%d:%d "frame_%04d.png"
    and place frames into `Background/finish_frames`.
    """
    if not os.path.isdir(frame_dir):
        return False
    pattern = os.path.join(frame_dir, "*")
    files = sorted([f for f in glob.glob(pattern) if f.lower().endswith((".png", ".jpg", ".jpeg"))])
    if not files:
        return False

    play_clock = pygame.time.Clock()
    for filepath in files:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            # allow user to skip the video
            if event.type == pygame.KEYDOWN and event.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_ESCAPE):
                return True

        try:
            img = pygame.image.load(filepath).convert()
        except Exception:
            # skip bad frame
            continue
        img = pygame.transform.scale(img, (GAME_WIDTH, GAME_HEIGHT))
        surface.blit(img, (0, 0))
        pygame.display.update()
        play_clock.tick(fps)
    return True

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
        elif event.type == pygame.KEYDOWN:
            # level-complete input handling
            if game_finished:
                if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    # next level or wrap to first
                    next_idx = current_level + 1 if current_level + 1 < len(LEVELS) else 0
                    load_level(next_idx)
                    game_finished = False
                elif event.key == pygame.K_r:
                    # retry
                    load_level(current_level)
                    game_finished = False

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

        # finish detection: when the rightmost tile has moved inside/below the screen width
        try:
            rightmost_x = max([t.x for t in tiles + background_tiles])
        except Exception:
            rightmost_x = 0
        if not game_finished and not game_over and rightmost_x <= GAME_WIDTH:
            game_finished = True
            # stop horizontal motion
            player.velocity_x = 0

        draw(window, player, tiles, background_tiles, metalls, metall_bullets, items, spikes, bladers, game_over, game_finished, game_font)
        pygame.display.update()
        clock.tick(60) #60 frames per second (fps)
        # If game over just occurred, play the finish video once (Windows)
        # if game_over and not video_played:
        #     try:
        #         if os.path.isfile(FINISH_VIDEO_PATH):
        #             os.startfile(FINISH_VIDEO_PATH)
        #         else:
        #             # fallback: attempt to open with the default application using start (shell)
        #             os.system(f'start "" "{FINISH_VIDEO_PATH}"')
        #     except Exception:
        #         pass
        #     video_played = True
