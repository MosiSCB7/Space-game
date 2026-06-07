# Space-game
import pgzrun
import random
import pygame

WIDTH = 1920
HEIGHT = 1080

# Geschwindigkeiten
MOVE_SPEED = 5
METEOR_SPEED_BASE = 3
METEOR_SPEED = 3
SPAWN_DELAY = 50
BULLET_SPEED = 15

# Hintergrund
background_surface = pygame.transform.scale(images.purple, (WIDTH, HEIGHT))

# Spieler
hero = Actor("playership3_orange", anchor=("center", "center"))
hero.pos = (100, HEIGHT // 2)
hero.angle = 270

# Liste für Bullets
bullets = []
#Bombe 
bomb_types = ["spacemissiles_003","spacemissiles_004","spacemissiles_005","spacemissiles_006",
            "spacemissiles_007","spacemissiles_008","spacemissiles_009","spacemissiles_010",
            "spacemissiles_011",

]
bombs = []
bomb_spawn_counter = 0
# Meteoriten
meteorite_types = [
    "meteorbrown_big4","meteorbrown_big1","meteorbrown_big2",
    "meteorbrown_big3","meteorbrown_med1","meteorbrown_small1",
    "meteorbrown_tiny1","meteorgrey_big1","meteorgrey_big2",
    "meteorgrey_big4","meteorgrey_med1","meteorgrey_med2",
    "meteorgrey_small1",
]

meteorites = []
spawn_counter = 0
meteor_spawn_counter = 0
bomb_spawn_counter = 0

# Game State
game_over = False
level_up_screen = False
restart_button_rect = None
level_up_button_rect = None
current_level = 1
# Start Screen
show_start_screen = True
start_button_rect = None


# Planet am rechten Rand
planet_side = Actor("todesstern2", anchor=("center", "center"))
planet_side.midright = (WIDTH + planet_side.width // 2, random.randint(50, HEIGHT - 50))

# Planet am linken Rand
planet_side_left = Actor("planet01", anchor=("center", "center"))
planet_side_left.midleft = (-planet_side_left.width // 2, HEIGHT // 2)

# Planet02klein bei 500, 500
planet_center = Actor("planet02klein", anchor=("center", "center"))
planet_center.center = (1200, 250)


def spawn_meteorite():
    meteor_type = random.choice(meteorite_types)

    meteor = Actor(meteor_type, anchor=("center", "center"))

    meteor.x = WIDTH + 50
    meteor.y = random.randint(50, HEIGHT - 50)

    meteorites.append(meteor)

def spawn_bombe():
    bomb_type = random.choice(bomb_types)

    bomb = Actor(bomb_type, anchor=("center", "center"))
    bomb.angle = 90

    bomb.x = WIDTH + 50

    # Vermeide Spawn direkt innerhalb eines Meteoriten
    for _ in range(20):
        bomb.y = random.randint(50, HEIGHT - 50)
        if not any(bomb.colliderect(meteor) for meteor in meteorites):
            break

    bombs.append(bomb)


def shoot():
    bullet = Actor("laserblue04", anchor=("center", "center"))
    bullet.angle = 270

    # Bullet vorne am Schiff
    bullet.pos = (hero.x + 40, hero.y)

    bullet.vx = BULLET_SPEED

    bullets.append(bullet)

def restart_game():
    global meteorites
    global bullets
    global bombs
    global meteor_spawn_counter
    global bomb_spawn_counter
    global game_over
    global current_level
    global METEOR_SPEED

    # Spieler zurücksetzen
    hero.pos = (100, HEIGHT // 2)

    # Listen leeren
    meteorites.clear()
    bullets.clear()
    bombs.clear()

    # Counter zurücksetzen
    meteor_spawn_counter = 0
    bomb_spawn_counter = 0
    
    # Game-Over State zurücksetzen
    game_over = False
    current_level = 1
    METEOR_SPEED = METEOR_SPEED_BASE

def level_up():
    global meteorites
    global bullets
    global bombs
    global meteor_spawn_counter
    global bomb_spawn_counter
    global level_up_screen
    global current_level
    global METEOR_SPEED
    
    # Level erhöhen
    current_level += 1
    
    # Geschwindigkeit erhöhen (0.5 pro Level), maximal +3.5 über dem Basiswert
    METEOR_SPEED = METEOR_SPEED_BASE + min((current_level - 1) * 0.5, 3.5)
    
    # Todesstern neu positionieren
    planet_side.midright = (WIDTH + planet_side.width // 2, random.randint(50, HEIGHT - 50))
    
    # Listen leeren
    meteorites.clear()
    bullets.clear()
    bombs.clear()
    
    # Counter zurücksetzen
    meteor_spawn_counter = 0
    bomb_spawn_counter = 0
    
    # Level-Up Screen anzeigen
    level_up_screen = True

# Tastendruck
def on_key_down(key):
    # Nur im Spiel schießen (nicht im Start-, Level-Up- oder Game-Over-Screen)
    if key == keys.SPACE and not show_start_screen and not level_up_screen and not game_over:
        shoot()

# Mauseingaben
def on_mouse_down(pos):
    global restart_button_rect, game_over, level_up_button_rect, level_up_screen
    # Startbildschirm anklicken
    global start_button_rect, show_start_screen
    if show_start_screen and start_button_rect and start_button_rect.collidepoint(pos):
        show_start_screen = False
        return

    if game_over and restart_button_rect and restart_button_rect.collidepoint(pos):
        restart_game()
    if level_up_screen and level_up_button_rect and level_up_button_rect.collidepoint(pos):
        level_up_screen = False


def draw():
    global restart_button_rect, level_up_button_rect, start_button_rect
    
    screen.surface.blit(background_surface, (0, 0))

    # Start Screen
    if show_start_screen:
        # Halbtransparenter Overlay
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(220)
        overlay.fill((0, 0, 0))
        screen.surface.blit(overlay, (0, 0))

        # Titel
        title_text = pygame.font.Font(None, 160).render("Space Game", True, (255, 255, 255))
        title_rect = title_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 150))
        screen.surface.blit(title_text, title_rect)

        # Start Button
        button_width = 300
        button_height = 100
        button_x = (WIDTH - button_width) // 2
        button_y = HEIGHT // 2
        start_button_rect = pygame.Rect(button_x, button_y, button_width, button_height)

        pygame.draw.rect(screen.surface, (0, 150, 255), start_button_rect)
        pygame.draw.rect(screen.surface, (255, 255, 255), start_button_rect, 3)

        # Button Text
        button_text = pygame.font.Font(None, 60).render("START", True, (255, 255, 255))
        button_text_rect = button_text.get_rect(center=start_button_rect.center)
        screen.surface.blit(button_text, button_text_rect)

        return
    # Planeten zeichnen
    planet_side.draw()
    planet_side_left.draw()
    planet_center.draw()
    hero.draw()

    # Bullets zeichnen
    for bullet in bullets:
        bullet.draw()

    # Meteoriten zeichnen
    for meteor in meteorites:
        meteor.draw()
    # Bombe zeichnen
    for bomb in bombs:
        bomb.draw()
    
    # Level-Up Screen
    if level_up_screen:
        # Halbtransparenter Overlay
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(200)
        overlay.fill((0, 0, 0))
        screen.surface.blit(overlay, (0, 0))
        
        # "LEVEL UP" Text
        level_up_text = pygame.font.Font(None, 120).render("LEVEL UP", True, (0, 255, 0))
        text_rect = level_up_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 100))
        screen.surface.blit(level_up_text, text_rect)
        
        # Level Anzeige
        level_text = pygame.font.Font(None, 80).render(f"Level {current_level}", True, (255, 255, 0))
        level_rect = level_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.surface.blit(level_text, level_rect)
        
        # Continue Button
        button_width = 300
        button_height = 80
        button_x = (WIDTH - button_width) // 2
        button_y = HEIGHT // 2 + 150
        level_up_button_rect = pygame.Rect(button_x, button_y, button_width, button_height)
        
        pygame.draw.rect(screen.surface, (0, 150, 255), level_up_button_rect)
        pygame.draw.rect(screen.surface, (255, 255, 255), level_up_button_rect, 3)
        
        # Button Text
        button_text = pygame.font.Font(None, 50).render("CONTINUE", True, (255, 255, 255))
        button_text_rect = button_text.get_rect(center=level_up_button_rect.center)
        screen.surface.blit(button_text, button_text_rect)
    
    # Game-Over Screen
    if game_over:
        # Halbtransparenter Overlay
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(200)
        overlay.fill((0, 0, 0))
        screen.surface.blit(overlay, (0, 0))
        
        # "GAME OVER" Text
        game_over_text = pygame.font.Font(None, 120).render("GAME OVER", True, (255, 0, 0))
        text_rect = game_over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 100))
        screen.surface.blit(game_over_text, text_rect)
        
        # Restart Button
        button_width = 300
        button_height = 80
        button_x = (WIDTH - button_width) // 2
        button_y = HEIGHT // 2 + 80
        restart_button_rect = pygame.Rect(button_x, button_y, button_width, button_height)
        
        pygame.draw.rect(screen.surface, (0, 200, 0), restart_button_rect)
        pygame.draw.rect(screen.surface, (255, 255, 255), restart_button_rect, 3)
        
        # Button Text
        button_text = pygame.font.Font(None, 50).render("RESTART", True, (255, 255, 255))
        button_text_rect = button_text.get_rect(center=restart_button_rect.center)
        screen.surface.blit(button_text, button_text_rect)
    



def update():
    global spawn_counter
    global bomb_spawn_counter
    global game_over
    global level_up_screen
    
    if game_over or level_up_screen or show_start_screen:
        return
       

    # Spielerbewegung
    if keyboard.left:
        hero.x -= MOVE_SPEED

    if keyboard.right:
        hero.x += MOVE_SPEED

    if keyboard.up:
        hero.y -= MOVE_SPEED

    if keyboard.down:
        hero.y += MOVE_SPEED

    # Bildschirmgrenzen
    hero.x = max(0, min(WIDTH, hero.x))
    hero.y = max(0, min(HEIGHT, hero.y))

    # Meteoriten spawnen
    spawn_counter += 1

    if spawn_counter >= 35:
        spawn_meteorite()
        spawn_counter = 0

    # Bombe spawnen
    bomb_spawn_counter += 1

    if bomb_spawn_counter >= 200:
        spawn_bombe()
        bomb_spawn_counter = 0

    # Bullets bewegen
    for bullet in bullets[:]:

        bullet.x += bullet.vx

        # Bullet löschen wenn außerhalb
        if bullet.x > WIDTH + 100:
            bullets.remove(bullet)

    # Meteoriten bewegen
    for meteor in meteorites[:]:

        meteor.x -= METEOR_SPEED

        if meteor.x < -100:
            meteorites.remove(meteor)
    
    # Bombe bewegen
    for bomb in bombs[:]:

        bomb.x -= METEOR_SPEED

        if bomb.x < -100:
            bombs.remove(bomb)

    for bullet in bullets[:]:
        for meteor in meteorites[:]:

            if bullet.colliderect(meteor):

                if bullet in bullets:
                    bullets.remove(bullet)

    

                break
    # Bullet trifft Bombe
    for bullet in bullets[:]:
        for bomb in bombs[:]:

            if bullet.colliderect(bomb):

                if bullet in bullets:
                    bullets.remove(bullet)

                if bomb in bombs:
                    bombs.remove(bomb)

    

                break


    # Spieler trifft Meteor
    for meteor in meteorites[:]:
        if hero.colliderect(meteor):
            game_over = True
            break

    # Spieler trifft Bombe
    for bomb in bombs[:]:
        if hero.colliderect(bomb):
            game_over = True
            break

    # Planet trifft Bombe
    for bomb in bombs[:]:
        if planet_side_left.colliderect(bomb):
            game_over = True
            break

    # Spieler trifft Todestern (Level Up)
    if hero.colliderect(planet_side):
        level_up()
        hero.pos = (100, HEIGHT // 2)


pgzrun.go()