import pygame
from random import randint
from os.path import join



#General setup
pygame.init()
WINDOW_WIDTH, WINDOW_HEIGHT = 1280, 720
display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Space shooter")
running = True
clock = pygame.time.Clock()
framerate = 59.95

#Plain surface:
surf = pygame.Surface((50, 50))
surf.fill ("orange")
x = 100


## Player
player_surface = pygame.image.load(join("images", "space_ship01.png")).convert_alpha()
player_rect = player_surface.get_frect(center = (WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2) )
player_direction = pygame.math.Vector2(0, 0)
player_speed = 300

## Star
star_surface = pygame.image.load(join("images", "star_01.png")).convert_alpha()
star_positions = [(randint(0, WINDOW_WIDTH), randint(0, WINDOW_HEIGHT)) for i in range (50)]

## Meteor
meteor_surface = pygame.image.load(join("images", "meteor_01.png")).convert_alpha()
meteor_rect = meteor_surface.get_frect(center = (WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2) )

## Laser
laser_surface = pygame.image.load(join("images", "laser_01.png")).convert_alpha()
laser_rect = laser_surface.get_frect(bottomleft = (( 0, WINDOW_HEIGHT)))


# rect
# plain_rect = pygame.FRect()

while running:
    dt = clock.tick(framerate) / 1000
    #Event loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Input
    keys = pygame.key.get_pressed()
    player_direction.x = int(keys[pygame.K_d] -int(keys[pygame.K_a]))
    player_direction.y = int(keys[pygame.K_s] -int(keys[pygame.K_w]))
    # Fix vector [1,1] > [1,0] for speed.
    player_direction = player_direction.normalize() if player_direction else player_direction
    recent_keys = pygame.key.get_just_pressed()
    if recent_keys[pygame.K_SPACE]:
        print("fire laser")

    #Draw the game
    display_surface.fill("grey22")
        #draw the stars
    for pos in star_positions:
        display_surface.blit(star_surface, pos)

        # draw meteor
    display_surface.blit(meteor_surface, meteor_rect)

        #draw laser
    display_surface.blit(laser_surface, laser_rect)

        #draw the ship
    display_surface.blit(player_surface, player_rect)
    player_rect.center += player_direction * player_speed * dt
    if player_rect.left < 0 or player_rect.right > WINDOW_WIDTH:
        player_direction.x *= -1
    if player_rect.top < 0 or player_rect.bottom > WINDOW_HEIGHT:
        player_direction.y *= -1
    display_surface.blit(player_surface, player_rect)

    pygame.display.update()


pygame.quit()