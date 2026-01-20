import pygame
from constants import *
from assets import load_all_assets

# Load assets once
assets = load_all_assets()

def draw(window, player, tiles, background_tiles, metalls, metall_bullets, items, spikes, bladers, game_over, game_finished, game_font):
    window.fill((20, 18, 167))
    window.blit(assets['background'], (-10, 0))

    for tile in background_tiles:
        if tile.x > GAME_WIDTH:
            break
        window.blit(tile.image, tile)

    for tile in tiles:
        if tile.x > GAME_WIDTH:
            break
        window.blit(tile.image, tile)
    
    for spike in spikes:
        if spike.x > GAME_WIDTH:
            break
        window.blit(spike.image, spike)

    player.update_image()
    window.blit(player.image, player)

    for bullet in player.bullets:
        window.blit(bullet.image, bullet)

    for metall in metalls:
        if metall.x <= GAME_WIDTH:
            metall.update_image()
            window.blit(metall.image, metall)
        for bullet in metall.bullets:
            window.blit(bullet.image, bullet)

    for bullet in metall_bullets:
        window.blit(bullet.image, bullet)

    for blader in bladers:
        if blader.x > GAME_WIDTH:
            break
        blader.update_image()
        window.blit(blader.image, blader)

    for item in items:
        if item.x > GAME_WIDTH:
            break
        window.blit(item.image, item)

    pygame.draw.rect(window, "black", (TILE_SIZE, TILE_SIZE, HEALTH_WIDTH, HEALTH_HEIGHT * player.max_health))
    for i in range(player.max_health - player.health, player.max_health):
        window.blit(assets['health'], (TILE_SIZE, TILE_SIZE + i*HEALTH_HEIGHT, HEALTH_WIDTH, HEALTH_HEIGHT))

    #score
    text_score = str(player.score)
    while len(text_score) < 7: #7 digits in score
        text_score = "0" + text_score
    text_surface = game_font.render(text_score, False, "white")
    window.blit(text_surface, (GAME_WIDTH/2, TILE_SIZE/2))

    if game_over:
        text_surface = game_font.render("Game Over:", False, "white")
        window.blit(text_surface, (GAME_WIDTH/8, GAME_HEIGHT/2))
        text_surface = game_font.render("Press [Enter] to Restart", False, "white")
        window.blit(text_surface, (GAME_WIDTH/8, GAME_HEIGHT/2 + TILE_SIZE))
    if game_finished:
        text_surface = game_font.render("Level Complete!", False, "white")
        window.blit(text_surface, (GAME_WIDTH/3, GAME_HEIGHT/2 - TILE_SIZE))
        text_surface = game_font.render("[Enter] Next Level  |  [R] Retry", False, "white")
        window.blit(text_surface, (GAME_WIDTH/6, GAME_HEIGHT/2))
