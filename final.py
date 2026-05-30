#Imported libraries
import pygame
import sys
import time

#Initialization
pygame.init()

#Size variables
WIDTH = 800
HEIGHT = 600

#Score
score = 0

#creating screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space invaders")

#Classes for sprites
class Player(pygame.sprite.Sprite):
    def __init__(self, image_path, start_x, start_y):
        super().__init__()
        self.image = pygame.image.load(image_path).convert_alpha()
        self.rect = self.image.get_rect()
        self.x = float(start_x)
        self.y = float(start_y)
        self.rect.x = int(self.x)
        self.rect.y = int(self.y)

    def update_position(self, nx, ny):
        self.x = nx
        self.y = ny
        self.rect.x = int(self.x)
        self.rect.y = int(self.y)

class Enemy(pygame.sprite.Sprite):
    def __init__(self, image_path, start_x, start_y):
        super().__init__()
        self.image = pygame.image.load(image_path).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.x = start_x
        self.rect.y = start_y

#Player
player_x, player_y = 370, 500
player = Player("player.png", player_x, player_y)

#Enemies
enemy_group = pygame.sprite.Group()
total_enemies = 12
spacing = WIDTH // total_enemies

for i in range(total_enemies):
    enemy_spawn_x = (i * spacing) + 10
    enemy_spawn_y = 50
    new_enemy = Enemy("enemy.png", enemy_spawn_x, enemy_spawn_y)
    enemy_group.add(new_enemy)

#Bullet vairiables
bullets = []
last_shot_time = 0

#Endgame bgs
lose_img = pygame.image.load("You lose.png")
win_img = pygame.image.load("win.png")

#Functions

#game ended
def game_over():
    screen.blit(lose_img, (0, 0))
    pygame.display.update()
    time.sleep(10)
    pygame.quit()
    sys.exit()

def game_win():
    screen.blit(win_img, (0, 0))
    pygame.display.update()
    time.sleep(10)
    pygame.quit()
    sys.exit()

#Enemy movement
def move_enemies_down(target_group, speed):
    for enemy in target_group:
        enemy.rect.y += speed

#Bullet function
def manage_bullet(shoot_input_pressed, p_x, p_y, target_enemies, game_screen, cooldown_ms):
    global bullets, last_shot_time, score
    
    current_time = pygame.time.get_ticks()
    
    if shoot_input_pressed and (current_time - last_shot_time >= cooldown_ms):
        new_bullet_x = p_x + 16
        new_bullet_y = p_y - 10
        new_bullet_sprite = Player("bullet.png", new_bullet_x, new_bullet_y)
        
        bullets.append({
            "sprite": new_bullet_sprite,
            "x": new_bullet_x,
            "y": new_bullet_y
        })
        last_shot_time = current_time

    for i in range(len(bullets) - 1, -1, -1):
        b = bullets[i]
        
        b["y"] -= 7
        b["sprite"].rect.y = b["y"]
        
        game_screen.blit(b["sprite"].image, b["sprite"].rect)

        if b["y"] <= 0:
            bullets.pop(i)
            continue

        hit_enemies = pygame.sprite.spritecollide(b["sprite"], target_enemies, True)
        if hit_enemies:
            bullets.pop(i)
            score += 1
            break

#Load bg
background = pygame.image.load("bg.png")

#basic variables
clock = pygame.time.Clock()
FPS = 60
running = True

#Main loop
while running:
    #Add bg
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))
    
    #Makes sure bullets don't fly everywhere
    shoot_pressed = False

    #All the events

    for event in pygame.event.get():
        #End the game
        if event.type == pygame.QUIT:
            running = False
        
        #Keys
        if event.type == pygame.KEYDOWN:
            #Shoot bullet
            if event.key == pygame.K_SPACE:
                shoot_pressed = True
    

    keys = pygame.key.get_pressed()
    #Movemoent
    if keys[pygame.K_a]:
        player_x -= 5
    if keys[pygame.K_d]:
        player_x += 5
    

    #Reset to center
    if player_x <= 10:
        player_x = 10
    if player_x >= 740:
        player_x = 740
    
    #Updating
    player.update_position(player_x, player_y)
    screen.blit(player.image, player.rect)
    
    #Moves enemies down
    move_enemies_down(enemy_group, 1)
    enemy_group.draw(screen)

    #Controls bullets
    manage_bullet(shoot_pressed, player_x, player_y, enemy_group, screen, 300)
    
    #Game over conditionals

    #Win
    for enemy in enemy_group:
        if enemy.rect.y >= player_y:
            game_over()

    #Loss     
    if len(enemy_group) == 0:
        game_win()

    #Update the display
    pygame.display.update()
    #Clock ticking
    clock.tick(FPS)

#End the game
pygame.quit()
sys.exit()
#Bye