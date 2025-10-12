import pygame
import os
from constants import *

def load_image(image_name, scale=None):
    image = pygame.image.load(os.path.join("images", image_name))
    if scale is not None:
        image = pygame.transform.scale(image, scale)
    return image

# Load all game images
def load_all_assets():
    assets = {}
    
    # Background
    assets['background'] = load_image("background.png")
    
    # Player images
    assets['player_right'] = load_image("megaman-right.png", (PLAYER_WIDTH, PLAYER_HEIGHT))
    assets['player_left'] = load_image("megaman-left.png", (PLAYER_WIDTH, PLAYER_HEIGHT))
    assets['player_jump_right'] = load_image("megaman-right-jump.png", (PLAYER_JUMP_WIDTH, PLAYER_JUMP_HEIGHT))
    assets['player_jump_left'] = load_image("megaman-left-jump.png", (PLAYER_JUMP_WIDTH, PLAYER_JUMP_HEIGHT))
    assets['player_shoot_right'] = load_image("megaman-right-shoot.png", (PLAYER_SHOOT_WIDTH, PLAYER_HEIGHT))
    assets['player_shoot_left'] = load_image("megaman-left-shoot.png", (PLAYER_SHOOT_WIDTH, PLAYER_HEIGHT))
    assets['player_jump_shoot_right'] = load_image("megaman-right-jump-shoot.png", (PLAYER_JUMP_SHOOT_WIDTH, PLAYER_JUMP_HEIGHT))
    assets['player_jump_shoot_left'] = load_image("megaman-left-jump-shoot.png", (PLAYER_JUMP_SHOOT_WIDTH, PLAYER_JUMP_HEIGHT))
    assets['player_bullet'] = load_image("bullet.png", (PLAYER_BULLET_WIDTH, PLAYER_BULLET_HEIGHT))
    
    # Player walk animations
    assets['player_walk_right'] = [load_image(f"megaman-right-walk{i}.png", (PLAYER_WALK_WIDTH, PLAYER_WALK_HEIGHT)) for i in range(4)]
    assets['player_walk_left'] = [load_image(f"megaman-left-walk{i}.png", (PLAYER_WALK_WIDTH, PLAYER_WALK_HEIGHT)) for i in range(4)]
    assets['player_walk_shoot_right'] = [load_image(f"megaman-right-walk-shoot{i}.png", (PLAYER_WALK_SHOOT_WIDTH, PLAYER_WALK_HEIGHT)) for i in range(4)]
    assets['player_walk_shoot_left'] = [load_image(f"megaman-left-walk-shoot{i}.png", (PLAYER_WALK_SHOOT_WIDTH, PLAYER_WALK_HEIGHT)) for i in range(4)]
    
    # Tile images
    assets['floor_tile'] = load_image("floor-tile.png", (TILE_SIZE, TILE_SIZE))
    assets['wall_tile'] = load_image("wall-tile.png", (TILE_SIZE, TILE_SIZE))
    assets['beam_tile'] = load_image("beam-tile.png", (TILE_SIZE, TILE_SIZE))
    assets['rock_tile1'] = load_image("rock-tile1.png", (TILE_SIZE, TILE_SIZE))
    assets['rock_tile2'] = load_image("rock-tile2.png", (TILE_SIZE, TILE_SIZE))
    assets['rock_tile3'] = load_image("rock-tile3.png", (TILE_SIZE, TILE_SIZE))
    assets['rock_tile4'] = load_image("rock-tile4.png", (TILE_SIZE, TILE_SIZE))
    assets['door_tile'] = load_image("door-tile.png", (TILE_SIZE, TILE_SIZE))
    assets['room_tile'] = load_image("room-tile.png", (TILE_SIZE, TILE_SIZE))
    assets['spike'] = load_image("spike.png", (TILE_SIZE, TILE_SIZE))
    
    # Enemy images
    assets['metall_right'] = load_image("metall-right.png", (METALL_WIDTH, METALL_HEIGHT))
    assets['metall_left'] = load_image("metall-left.png", (METALL_WIDTH, METALL_HEIGHT))
    assets['metall_guard_right'] = load_image("metall-right-guard.png", (METALL_WIDTH, METALL_HEIGHT))
    assets['metall_guard_left'] = load_image("metall-left-guard.png", (METALL_WIDTH, METALL_HEIGHT))
    assets['metall_bullet'] = load_image("metall-bullet.png", (METALL_BULLET_WIDTH, METALL_BULLET_HEIGHT))
    assets['blader_right'] = load_image("blader-right.png", (BLADER_WIDTH, BLADER_HEIGHT))
    assets['blader_left'] = load_image("blader-left.png", (BLADER_WIDTH, BLADER_HEIGHT))
    
    # Item images
    assets['health'] = load_image("health.png", (HEALTH_WIDTH, HEALTH_HEIGHT))
    assets['life_energy'] = load_image("life-energy.png", (LIFE_ENERGY_WIDTH, LIFE_ENERGY_HEIGHT))
    assets['big_life_energy'] = load_image("big-life-energy.png", (BIG_LIFE_ENERGY_WIDTH, BIG_LIFE_ENERGY_HEIGHT))
    assets['score_ball'] = load_image("score-ball.png", (TILE_SIZE/2, TILE_SIZE/2))
    
    return assets
