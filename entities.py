import pygame
import random
from constants import *
from assets import load_all_assets

# Load assets once
assets = load_all_assets()

class Player(pygame.Rect):
    class Bullet(pygame.Rect):
        def __init__(self, player):
            if player.direction == "left":
                pygame.Rect.__init__(self, player.x, player.y + TILE_SIZE/2,
                                     PLAYER_BULLET_WIDTH, PLAYER_BULLET_HEIGHT)
                self.velocity_x = -PLAYER_BULLET_VELOCITY_X
            elif player.direction == "right":
                pygame.Rect.__init__(self, player.x + player.width, player.y + TILE_SIZE/2,
                                     PLAYER_BULLET_WIDTH, PLAYER_BULLET_HEIGHT)
                self.velocity_x = PLAYER_BULLET_VELOCITY_X
            self.image = assets['player_bullet']
            self.used = False

    def __init__(self):
        pygame.Rect.__init__(self, PLAYER_X, PLAYER_Y, PLAYER_WIDTH, PLAYER_HEIGHT)
        self.image = assets['player_right']
        self.velocity_x = 0
        self.velocity_y = 0
        self.direction = "right"
        self.jumping = False
        self.invincible = False
        self.max_health = 28
        self.health = self.max_health
        self.shooting = False
        self.bullets = []
        self.score = 0
        self.walking = False
        self.current_walk_index = 0
        self.last_updated_walk_index = pygame.time.get_ticks()
    
    def update_image(self):
        if self.walking and not self.jumping:
            if self.shooting:
                if self.direction == "right":
                    self.image = assets['player_walk_shoot_right'][self.current_walk_index]
                elif self.direction == "left":
                    self.image = assets['player_walk_shoot_left'][self.current_walk_index]
            else:
                if self.direction == "right":
                    self.image = assets['player_walk_right'][self.current_walk_index]
                elif self.direction == "left":
                    self.image = assets['player_walk_left'][self.current_walk_index]
            self.update_walking_animation()
        else:
            self.current_walk_index = 0

            if self.jumping and self.shooting:
                if self.direction == "right":
                    self.image = assets['player_jump_shoot_right']
                elif self.direction == "left":
                    self.image = assets['player_jump_shoot_left']
            elif self.shooting:
                if self.direction == "right":
                    self.image = assets['player_shoot_right']
                elif self.direction == "left":
                    self.image = assets['player_shoot_left']
            elif self.jumping:
                if self.direction == "right":
                    self.image = assets['player_jump_right']
                elif self.direction == "left":
                    self.image = assets['player_jump_left']
            else:
                if self.direction == "right":
                    self.image = assets['player_right']
                elif self.direction == "left":
                    self.image = assets['player_left']
    
    def update_walking_animation(self):
        now = pygame.time.get_ticks()
        if now - self.last_updated_walk_index > 250:
            self.last_updated_walk_index = now
            self.current_walk_index = (self.current_walk_index + 1) % len(assets['player_walk_right'])
    
    def set_invincible(self, invincible_end_event, milliseconds=1000):
        self.invincible = True
        pygame.time.set_timer(invincible_end_event, milliseconds, 1) #event called, milliseconds, repetitions
    
    def set_shooting(self, shooting_end_event):
        if not self.shooting:
            self.shooting = True
            self.bullets.append(Player.Bullet(self))
            pygame.time.set_timer(shooting_end_event, 250, 1)

class Metall(pygame.Rect):
    class Bullet(pygame.Rect):
        def __init__(self, metall, velocity_y):
            if metall.direction == "left":
                pygame.Rect.__init__(self, metall.x, metall.y + TILE_SIZE/2,
                                     METALL_BULLET_WIDTH, METALL_BULLET_HEIGHT)
                self.velocity_x = -METALL_BULLET_VELOCITY_X
            elif metall.direction == "right":
                pygame.Rect.__init__(self, metall.x + metall.width, metall.y + TILE_SIZE/2,
                                     METALL_BULLET_WIDTH, METALL_BULLET_HEIGHT)
                self.velocity_x = METALL_BULLET_VELOCITY_X
            self.velocity_y = velocity_y
            self.image = assets['metall_bullet']
            self.used = False                

    def __init__(self, x, y):
        pygame.Rect.__init__(self, x, y, METALL_WIDTH, METALL_HEIGHT)
        self.image = assets['metall_left']
        self.velocity_y = 0
        self.direction = "left"
        self.jumping = False
        self.health = 1
        self.bullets = []
        self.last_fired = pygame.time.get_ticks() #time in ms after pygame.initialize
        self.guarding = False
    
    def update_image(self):
        if self.direction == "right":
            if self.guarding:
                self.image = assets['metall_guard_right']
            else:
                self.image = assets['metall_right']
        elif self.direction == "left":
            if self.guarding:
                self.image = assets['metall_guard_left']
            else:
                self.image = assets['metall_left']
    
    def set_shooting(self, player):
        if abs(self.x - player.x) <= TILE_SIZE*4:
            self.guarding = False
            now = pygame.time.get_ticks()
            if now - self.last_fired > 1000:
                self.last_fired = now
                self.bullets.append(Metall.Bullet(self, -METALL_BULLET_VELOCITY_Y))
                self.bullets.append(Metall.Bullet(self, 0))
                self.bullets.append(Metall.Bullet(self, METALL_BULLET_VELOCITY_Y))
        else:
            self.guarding = True

class Blader(pygame.Rect):
    def __init__(self, x, y):
        pygame.Rect.__init__(self, x, y, BLADER_WIDTH, BLADER_HEIGHT)
        self.image = assets['blader_right']
        self.direction = "right"
        self.health = 3
        self.velocity_x = BLADER_VELOCITY_X
        self.velocity_y = BLADER_VELOCITY_Y
        self.start_x = x
        self.start_y = y
        self.max_range_x = TILE_SIZE*4
        self.max_range_y = TILE_SIZE
    
    def update_image(self):
        if self.direction == "right":
            self.image = assets['blader_right']
        elif self.direction == "left":
            self.image = assets['blader_left']

class Tile(pygame.Rect):
    def __init__(self, x, y, image):
        pygame.Rect.__init__(self, x, y, TILE_SIZE, TILE_SIZE)
        self.image = image

class Item(pygame.Rect):
    def __init__(self, x, y, image):
        pygame.Rect.__init__(self, x, y, image.get_width(), image.get_height())
        self.image = image
        self.jumping = False
        self.velocity_y = ITEM_VELOCITY_Y
        self.used = False

def drop_item(character):
    random_number = random.randint(1, 100) #inclusive of 100
    if 0 < random_number <= 20:
        return Item(character.x, character.y, assets['big_life_energy'])
    elif 20 < random_number <= 50:
        return Item(character.x, character.y, assets['life_energy'])
    elif 50 < random_number <= 75:
        return Item(character.x, character.y, assets['score_ball'])
    return None
