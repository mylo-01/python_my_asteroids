import pygame
from random import randint, uniform
from os.path import join

# Classes:
class Player(pygame.sprite.Sprite):
    def __init__(self, groups):
        super().__init__(groups)
        self.image = pygame.image.load(join("images", "space_ship01.png")).convert_alpha()
        self.rect = self.image.get_frect(center = (WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2) )
        self.direction = pygame.Vector2()
        self.speed = 300
        #self.mask = pygame.mask.from_surface(self.image)

        # cooldown:
        self.can_shoot = True
        self.laser_shoot_time = 0
        self.cooldown_duration = 400 #miliseconds

        ## mask testing:
        #mask = pygame.mask.from_surface(self.image)
        #mask_surf = mask.to_surface()
        #mask_surf.set_colorkey("black")
        #self.image = mask_surf

        ## transform test:
        #self.image = pygame.transform.rotate(self.image, 90)

    def laser_timer(self):
        if not self.can_shoot:
            current_time = pygame.time.get_ticks()
            if current_time - self.laser_shoot_time >= self.cooldown_duration:
                self.can_shoot = True

    def update(self, dt):
        keys = pygame.key.get_pressed()
        self.direction.x = int(keys[pygame.K_d] -(keys[pygame.K_a]))
        self.direction.y = int(keys[pygame.K_s] -(keys[pygame.K_w]))
        self.direction = self.direction.normalize() if self.direction else self.direction
        self.rect.center += self.direction * self.speed * dt

        recent_keys = pygame.key.get_just_pressed()
        if recent_keys[pygame.K_SPACE] and self.can_shoot:
            Laser(laser_surf, self.rect.midtop, (all_sprites, laser_sprites))
            self.can_shoot = False
            self.laser_shoot_time = pygame.time.get_ticks()
            #laser_sound.play()
        
        self.laser_timer()

class Star(pygame.sprite.Sprite):

    
    def __init__(self, groups, surf):
        super().__init__(groups)
        self.image = surf
        self.rect = self.image.get_frect(center = (randint(0, WINDOW_WIDTH), randint(0, WINDOW_HEIGHT)))

class Laser(pygame.sprite.Sprite):
    def __init__(self, surf, pos, groups):
        super().__init__(groups)
        self.image = surf
        self.rect = self.image.get_frect(midbottom = pos)
        #self.mask = pygame.mask.from_surface(self.image)

    def update(self, dt):
        self.rect.centery -= 400 * dt
        if self.rect.bottom < 0:
            self.kill()
 
class Meteor(pygame.sprite.Sprite):
    def __init__(self, surf, pos, groups):
        super().__init__(groups)
        self.original_surf = surf
        self.image = surf
        self.rect = self.image.get_frect(center = pos)
        self.start_time = pygame.time.get_ticks()
        self.lifetime = 3000
        self.direction = pygame.math.Vector2(uniform(-0.5, 0.5), 1)
        self.speed = randint(400, 500)
        #self.mask = pygame.mask.from_surface(self.image)
        self.rotation_speed = randint(20, 80)
        self.rotation = 0
    
    def update(self, dt):
        self.rect.center += self.direction * self.speed * dt
        if pygame.time.get_ticks() -self.start_time >= self.lifetime:
            self.kill()
        self.rotation += self.rotation_speed * dt
        self.image = pygame.transform.rotate(self.original_surf, self.rotation)
        self.rect = self.image.get_frect(center = self.rect.center)

class AnimatedExplosion(pygame.sprite.Sprite):
    def __init__(self, frames, pos, groups):
        super().__init__(groups)
        self.frames = frames
        self.frames_index = 0
        self.image = self.frames[self.frames_index]
        self.rect = self.image.get_frect(center = pos)
    
    def update(self, dt):
        self.frames_index += 15 *dt
        if self.frames_index < len(self.frames):
            self.image = self.frames[int(self.frames_index) % len(self.frames)]
        else: 
            self.kill()

# Functions:
def collisions():
    global running
    colission_sprites = pygame.sprite.spritecollide(player, meteor_sprites, False, pygame.sprite.collide_mask) #check for collisions
    if colission_sprites:
        running = False
    
    for laser in laser_sprites:
        collided_sprites = pygame.sprite.spritecollide(laser, meteor_sprites, True)
        if collided_sprites:
            laser.kill()
            AnimatedExplosion(explosion_frames, laser.rect.midtop, all_sprites)

def display_score():
    current_time = str(int(pygame.time.get_ticks() / 100))
    text_surf = font.render(current_time, True, "#B2B2B2FF")
    #print(type(current_time))
    text_rect = text_surf.get_frect(midbottom = (WINDOW_WIDTH / 2, WINDOW_HEIGHT - 50))
    display_surface.blit(text_surf, text_rect)
    pygame.draw.rect(display_surface, "#B2B2B2FF", text_rect.inflate(20, 10).move(0, -8), 5, 10)

#General setup
pygame.init()
#pygame.mixer.init() NO SOUND FOR YOU. FEELS BAD USING WLS FOR THIS PROJECT.
WINDOW_WIDTH, WINDOW_HEIGHT = 1280, 720
display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Space shooter")
running = True
clock = pygame.time.Clock()
framerate = 0

# Sprite group
all_sprites = pygame.sprite.Group()
meteor_sprites = pygame.sprite.Group()
laser_sprites = pygame.sprite.Group()


# Import 
star_surf = pygame.image.load(join("images", "star_01.png")).convert_alpha()
laser_surf = pygame.image.load(join("images", "laser_01.png")).convert_alpha()
meteor_surf = pygame.image.load(join("images", "meteor_01.png")).convert_alpha()
    #Text
font = pygame.font.Font(join("images", "font_01.otf"), 60)
    #Animation Frames:
number_of_explosion_frames = 12
explosion_frames = [pygame.image.load(
                    join("images", "explosion", f"{i+1}.png")).convert_alpha() for i in range(number_of_explosion_frames)]
#print(len(explosion_frames))
    #Sound :(
#laser_sound = pygame.mixer.Sound(join("sounds", "laser_sound.mp3"))




# Initialize sprites:
for i in range(35):
    Star(all_sprites, star_surf)
player = Player(all_sprites)

#custom events -> meteor event:
meteor_event = pygame.event.custom_type()
pygame.time.set_timer(meteor_event, 300)

# GAME LOOP
while running:
    dt = clock.tick(framerate) / 1000
    #Event loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == meteor_event:
            x, y = randint(0, WINDOW_WIDTH), randint(-300, -200)
            Meteor(meteor_surf, (x, y), (all_sprites, meteor_sprites))

    # Update Sprites
    all_sprites.update(dt)
    collisions()

    #Draw the game
    display_surface.fill("#3e2e3f") #background before: bray22
    all_sprites.draw(display_surface) #sprites
    display_score()

    #Draw test:
    #pygame.draw.line(display_surface, "red", (0,0), pygame.mouse.get_pos(), 10)

    #Update
    pygame.display.update()


pygame.quit()