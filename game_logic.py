import pygame
import tile_map
from constants import *
from entities import *

def append_tiles(map_code, tile):
    if map_code < 0:
        return 'background'
    else:
        return 'foreground'

def create_map(game_map=None):
    """Create map structures from the provided `game_map`.
    If `game_map` is None, fall back to tile_map.OPTIMIZED_GAME_MAP1 for compatibility.
    """
    if game_map is None:
        game_map = tile_map.OPTIMIZED_GAME_MAP1

    tiles = []
    background_tiles = []
    metalls = []
    bladers = []
    spikes = []
    
    for column in range(len(game_map[0])):
        for row in range(len(game_map)):
            map_code = game_map[row][column]
            x = column * TILE_SIZE
            y = row * TILE_SIZE
            if map_code == 0: #empty tile
                continue
            elif abs(map_code) == 1:
                tile = Tile(x, y, assets['rock_tile1'])
                if map_code < 0:
                    background_tiles.append(tile)
                else:
                    tiles.append(tile)
            elif abs(map_code) == 2:
                tile = Tile(x, y, assets['rock_tile2'])
                if map_code < 0:
                    background_tiles.append(tile)
                else:
                    tiles.append(tile)
            elif abs(map_code) == 3:
                tile = Tile(x, y, assets['rock_tile3'])
                if map_code < 0:
                    background_tiles.append(tile)
                else:
                    tiles.append(tile)
            elif abs(map_code) == 4:
                tile = Tile(x, y, assets['rock_tile4'])
                if map_code < 0:
                    background_tiles.append(tile)
                else:
                    tiles.append(tile)
            elif abs(map_code) == 5:
                tile = Tile(x, y, assets['floor_tile'])
                if map_code < 0:
                    background_tiles.append(tile)
                else:
                    tiles.append(tile)
            elif abs(map_code) == 6:
                tile = Tile(x, y, assets['wall_tile'])
                if map_code < 0:
                    background_tiles.append(tile)
                else:
                    tiles.append(tile)
            elif map_code == 7:
                background_tiles.append(Tile(x, y, assets['beam_tile']))
            elif map_code == 8:
                spikes.append(Tile(x, y, assets['spike']))
            elif map_code == 9:
                background_tiles.append(Tile(x, y, assets['door_tile']))
            elif map_code == 10:
                background_tiles.append(Tile(x, y, assets['room_tile']))
            elif map_code == 11:
                metalls.append(Metall(x, y))
            elif map_code == 12:
                bladers.append(Blader(x, y))
    
    return tiles, background_tiles, metalls, bladers, spikes

def check_tile_collision(character, tiles):
    for tile in tiles:
        if character.colliderect(tile):
            return tile
        elif tile.x - character.x > GAME_WIDTH:
            return None
    return None

def check_tile_collision_x(character, tiles):
    tile = check_tile_collision(character, tiles)
    if tile is not None:
        if character.velocity_x < 0: #going left
            character.x = tile.x + tile.width #right side of tile
        elif character.velocity_x > 0: #going right
            character.x = tile.x - character.width #left side of tile
        character.velocity_x = 0

def check_tile_collision_y(character, tiles):
    tile = check_tile_collision(character, tiles)
    if tile is not None:
        if character.velocity_y < 0: #going up
                character.y = tile.y + tile.height #bottom of tile
        elif character.velocity_y > 0: #going down
            character.y = tile.y - character.height #top of tile
            character.jumping = False
        character.velocity_y = 0

def move_map_x(velocity_x, background_tiles, tiles, metalls, metall_bullets, items, spikes, bladers):
    for tile in background_tiles:
        tile.x += velocity_x

    for tile in tiles:
        tile.x += velocity_x
    
    for metall in metalls:
        metall.x += velocity_x
        for bullet in metall.bullets:
            bullet.x += velocity_x

    for bullet in metall_bullets:
        bullet.x += velocity_x
    
    for item in items:
        item.x += velocity_x
    
    for spike in spikes:
        spike.x += velocity_x
    
    for blader in bladers:
        blader.start_x += velocity_x
        blader.x += velocity_x

def move_player_x(velocity_x, player, background_tiles, tiles, metalls, metall_bullets, items, spikes, bladers):
    move_map_x(velocity_x, background_tiles, tiles, metalls, metall_bullets, items, spikes, bladers)
    tile = check_tile_collision(player, tiles)
    if tile is not None:
        move_map_x(-velocity_x, background_tiles, tiles, metalls, metall_bullets, items, spikes, bladers)

def move(player, tiles, background_tiles, metalls, metall_bullets, items, spikes, bladers, invincible_end_event, shooting_end_event):
    #y movement
    player.velocity_y += GRAVITY
    player.y += player.velocity_y
    check_tile_collision_y(player, tiles)

    for spike in spikes:
        if player.colliderect(spike):
            player.health = 0 #game over

    #bullets
    for bullet in player.bullets:
        bullet.x += bullet.velocity_x
        for metall in metalls:
            if metall.health > 0 and not bullet.used and bullet.colliderect(metall):
                bullet.used = True
                if not metall.guarding:
                    metall.health -= 1
                    if metall.health <= 0:
                        item = drop_item(metall)
                        if item:
                            items.append(item)
                        metall_bullets.extend(metall.bullets)
                        player.score += 500
        
        for blader in bladers:
            if blader.health > 0 and not bullet.used and bullet.colliderect(blader):
                bullet.used = True
                blader.health -= 1
                if blader.health <= 0:
                    item = drop_item(blader)
                    if item:
                        items.append(item)
                    player.score += 500
    
    player.bullets = [bullet for bullet in player.bullets if not bullet.used \
                      and bullet.x + bullet.width > 0 and bullet.x < GAME_WIDTH]
    metalls[:] = [metall for metall in metalls if metall.health > 0]
    bladers[:] = [blader for blader in bladers if blader.health > 0]

    #enemy y movement
    for metall in metalls:
        if player.x < metall.x:
            metall.direction = "left"
        else:
            metall.direction = "right"
        
        metall.velocity_y += GRAVITY
        metall.y += metall.velocity_y
        check_tile_collision_y(metall, tiles)

        if not player.invincible and player.colliderect(metall):
            player.health -= 1
            player.set_invincible(invincible_end_event)
        
        #enemy bullets
        metall.set_shooting(player)
        for bullet in metall.bullets:
            bullet.x += bullet.velocity_x
            bullet.y += bullet.velocity_y
            if not player.invincible and player.colliderect(bullet):
                player.health -= 2
                bullet.used = True
                player.set_invincible(invincible_end_event)
        
        metall.bullets = [bullet for bullet in metall.bullets if not bullet.used \
                          and bullet.x + bullet.width > 0 and bullet.x < GAME_WIDTH]

    for bullet in metall_bullets:
        bullet.x += bullet.velocity_x
        bullet.y += bullet.velocity_y
        if not player.invincible and player.colliderect(bullet):
            player.health -= 2
            bullet.used = True
            player.set_invincible(invincible_end_event)
    
    metall_bullets[:] = [bullet for bullet in metall_bullets if not bullet.used \
                        and bullet.x + bullet.width > 0 and bullet.x < GAME_WIDTH]

    for blader in bladers:
        if abs(blader.x + blader.velocity_x - blader.start_x) >= blader.max_range_x:
            blader.velocity_x *= -1
            if blader.velocity_x < 0:
                blader.direction = "left"
            elif blader.velocity_x > 0:
                blader.direction = "right"
        else:
            blader.x += blader.velocity_x

        if abs(blader.y + blader.velocity_y - blader.start_y) >= blader.max_range_y:
            blader.velocity_y *= -1
        else:
            blader.y += blader.velocity_y
        
        if not player.invincible and player.colliderect(blader):
            player.health -= 1
            player.set_invincible(invincible_end_event)

    for item in items:
        item.velocity_y += GRAVITY
        item.y += item.velocity_y
        check_tile_collision_y(item, tiles)
        if player.colliderect(item):
            item.used = True
            if item.image == assets['life_energy']:
                player.health = min(player.health + 2, player.max_health)
            elif item.image == assets['big_life_energy']:
                player.health = min(player.health + 8, player.max_health)
            elif item.image == assets['score_ball']:
                player.score += 1000
    items[:] = [item for item in items if not item.used]

    return player.health <= 0 or player.y > GAME_HEIGHT
