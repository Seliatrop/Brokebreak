"""Module Brick break"""


__author__ = "zheng_t"


import pygame
import random

# pygame setup
pygame.init()
pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)  # Buffer réduit pour moins de latence
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0

# Charger les sons (utilise .wav ou .ogg si possible pour moins de latence)
brique_sound = pygame.mixer.Sound("asset/brique.wav")  # Change en .wav si disponible
explosition_sound = pygame.mixer.Sound("asset/nuclear.wav")
explosion = pygame.mixer.Sound("asset/explosion.wav")
boing = pygame.mixer.Sound("asset/boing.wav")
uwu_sound = pygame.mixer.Sound("asset/uwu.wav")

# Charger et jouer la musique de fond en boucle
pygame.mixer.music.load("asset/bgm.wav")
pygame.mixer.music.play(-1)  # -1 = boucle infinie

# États du jeu
game_state = "start"

player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() - 30)
player2_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() - 50)
player_width = 100
player_height = 10

# Balle setup
ball_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
ball_velocity = pygame.Vector2(random.uniform(-200, 200), -200)  # direction aléatoire au départ
ball_radius = 12

# Score et vies
score = 0
lives = 3
font = pygame.font.Font(None, 36)
big_font = pygame.font.Font(None, 72)

# Briques setup
bricks = []
brick_width = 80
brick_height = 30
brick_padding = 5
brick_offset_top = 60
brick_offset_left = 10

# Couleurs selon la résistance
brick_colors = {
    1: "green",
    2: "yellow",
    3: "orange",
    4: "red",
    "explosive": "magenta"
}

# "none", "solo", "multi"
game_mode = "none"

cols = 15

for row in range(5):
    for col in range(cols):
        brick_x = brick_offset_left + col * (brick_width + brick_padding)
        brick_y = brick_offset_top + row * (brick_height + brick_padding)
        # 10% chance d'être explosif
        if random.random() < 0.1:
            bricks.append({"rect": pygame.Rect(brick_x, brick_y, brick_width, brick_height), "resistance": 1, "explosive": True, "row": row, "col": col})
        else:
            resistance = random.randint(1, 4)
            bricks.append({"rect": pygame.Rect(brick_x, brick_y, brick_width, brick_height), "resistance": resistance, "explosive": False, "row": row, "col": col})

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # Choix du mode de jeu au début
        if game_mode == "none" and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_e:
                game_mode = "solo"
                game_state = "start"
            elif event.key == pygame.K_u:
                game_mode = "multi"
                game_state = "start"
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE and game_state in ["start", "win", "lose"] and game_mode != "none":
            game_state = "playing"
            # Reset du jeu
            score = 0
            lives = 3
            ball_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
            ball_velocity = pygame.Vector2(random.uniform(-200, 200), -200)
            player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() - 30)
            player2_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() - 50)
            bricks = []
            for row in range(5):
                for col in range(cols):
                    brick_x = brick_offset_left + col * (brick_width + brick_padding)
                    brick_y = brick_offset_top + row * (brick_height + brick_padding)
                    # 10% chance d'être explosif
                    if random.random() < 0.1:
                        bricks.append({"rect": pygame.Rect(brick_x, brick_y, brick_width, brick_height), "resistance": 1, "explosive": True, "row": row, "col": col})
                    else:
                        resistance = random.randint(1, 4)
                        bricks.append({"rect": pygame.Rect(brick_x, brick_y, brick_width, brick_height), "resistance": resistance, "explosive": False, "row": row, "col": col})

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("purple")
    # https://www.freecodecamp.org/news/pygame-tutorial-build-a-bouncing-game/#heading-how-to-set-up-the-development-environment

    if game_mode == "none":
        title_text = big_font.render("BROKEBREAK", True, "white")
        mode_text = font.render("E : Solo   |   U : Multi", True, "white")
        screen.blit(title_text, (screen.get_width() // 2 - title_text.get_width() // 2, screen.get_height() // 2 - 50))
        screen.blit(mode_text, (screen.get_width() // 2 - mode_text.get_width() // 2, screen.get_height() // 2 + 50))
    elif game_state == "start":
        title_text = big_font.render("BROKEBREAK", True, "white")
        instruction_text = font.render("Appuyez sur ESPACE pour commencer", True, "white")
        if game_mode == "multi":
            instruction2_text = font.render("Joueur 2 : flèches gauche/droite", True, "white")
            screen.blit(instruction2_text, (screen.get_width() // 2 - instruction2_text.get_width() // 2, screen.get_height() // 2 + 90))
        screen.blit(title_text, (screen.get_width() // 2 - title_text.get_width() // 2, screen.get_height() // 2 - 50))
        screen.blit(instruction_text, (screen.get_width() // 2 - instruction_text.get_width() // 2, screen.get_height() // 2 + 50))

    elif game_state == "win":
        win_text = big_font.render("VICTOIRE!", True, "yellow")
        score_final = font.render(f"Score final: {score}", True, "white")
        restart_text = font.render("Appuyez sur ESPACE pour rejouer", True, "white")
        screen.blit(win_text, (screen.get_width() // 2 - win_text.get_width() // 2, screen.get_height() // 2 - 100))
        screen.blit(score_final, (screen.get_width() // 2 - score_final.get_width() // 2, screen.get_height() // 2))
        screen.blit(restart_text, (screen.get_width() // 2 - restart_text.get_width() // 2, screen.get_height() // 2 + 50))

    elif game_state == "lose":
        lose_text = big_font.render("GAME OVER", True, "red")
        score_final = font.render(f"Score final: {score}", True, "white")
        restart_text = font.render("Appuyez sur ESPACE pour rejouer", True, "white")
        screen.blit(lose_text, (screen.get_width() // 2 - lose_text.get_width() // 2, screen.get_height() // 2 - 100))
        screen.blit(score_final, (screen.get_width() // 2 - score_final.get_width() // 2, screen.get_height() // 2))
        screen.blit(restart_text, (screen.get_width() // 2 - restart_text.get_width() // 2, screen.get_height() // 2 + 50))

    elif game_state == "playing":
        # Dessine les briques
        for brick in bricks:
            color = brick_colors["explosive"] if brick.get("explosive") else brick_colors[brick["resistance"]]
            pygame.draw.rect(screen, color, brick["rect"])

        #joueur 1
        pygame.draw.rect(screen, "red", (player_pos.x, player_pos.y, player_width, player_height))
        #joueur 2 seulement en multi
        if game_mode == "multi":
            pygame.draw.rect(screen, "cyan", (player2_pos.x, player2_pos.y, player_width, player_height))

        # Dessine la balle
        pygame.draw.circle(screen, "white", (int(ball_pos.x), int(ball_pos.y)), ball_radius)

        # Affiche score et vies
        score_text = font.render(f"Score: {score}", True, "white")
        lives_text = font.render(f"Vies: {lives}", True, "white")
        screen.blit(score_text, (10, 10))
        screen.blit(lives_text, (screen.get_width() - 120, 10))

        # Mets a jour la position de la balle
        ball_pos.x += ball_velocity.x * dt
        ball_pos.y += ball_velocity.y * dt

        # Balle collision avec les murs
        if ball_pos.x - ball_radius <= 0 or ball_pos.x + ball_radius >= screen.get_width():
            ball_velocity.x *= -1
        if ball_pos.y - ball_radius <= 0:
            ball_velocity.y *= -1
        
        # Balle sort par le bas
        if ball_pos.y - ball_radius >= screen.get_height():
            lives -= 1
            if lives <= 0:
                game_state = "lose"
            else:
                ball_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
                ball_velocity = pygame.Vector2(random.uniform(-200, 200), -200)

        # Balle collision avec les briques
        for brick in bricks[:]:
            if brick["rect"].collidepoint(ball_pos.x, ball_pos.y):
                # Joue le son immédiatement à la collision
                if brick.get("explosive"):
                    explosion.play(fade_ms=0)
                else:
                    to_remove = []
                    brique_sound.play(fade_ms=0)
                # Ensuite, traite la suppression des briques
                if brick.get("explosive"):
                    # Trouver les briques autour (8 directions)
                    to_remove = []
                    for b in bricks:
                        if abs(b["row"] - brick["row"]) <= 1 and abs(b["col"] - brick["col"]) <= 1:
                            to_remove.append(b)
                    for b in to_remove:
                        if b in bricks:
                            bricks.remove(b)
                            score += 10
                else:
                    brick["resistance"] -= 1
                    if brick["resistance"] == 0:
                        bricks.remove(brick)
                        score += 10
                if abs(ball_pos.x - brick["rect"].left) < ball_radius or abs(ball_pos.x - brick["rect"].right) < ball_radius:
                    ball_velocity.x *= -1
                else:
                    ball_velocity.y *= -1
                break

        # vérif
        if len(bricks) == 0:
            game_state = "win"

        # collision avec la plateforme joueur 1
        if (ball_pos.y + ball_radius >= player_pos.y and 
            ball_pos.y + ball_radius <= player_pos.y + player_height and
            ball_pos.x >= player_pos.x and 
            ball_pos.x <= player_pos.x + player_width):
            boing.play(fade_ms=0)
            hit_pos = (ball_pos.x - player_pos.x) / player_width
            ball_velocity.x = (hit_pos - 0.5) * 2 * abs(ball_velocity.y)
            ball_velocity.y *= -1

        # collision avec la plateforme joueur 2 (multi uniquement)
        if game_mode == "multi":
            if (ball_pos.y + ball_radius >= player2_pos.y and 
                ball_pos.y + ball_radius <= player2_pos.y + player_height and
                ball_pos.x >= player2_pos.x and 
                ball_pos.x <= player2_pos.x + player_width):
                boing.play(fade_ms=0)
                hit_pos = (ball_pos.x - player2_pos.x) / player_width
                ball_velocity.x = (hit_pos - 0.5) * 2 * abs(ball_velocity.y)
                ball_velocity.y *= -1

        keys = pygame.key.get_pressed()

        # triche pour gagner instantanément
        if keys[pygame.K_m]:
            game_state = "win"

        # Ctrl joueur 1
        if keys[pygame.K_a]:
            player_pos.x -= 300 * dt
            if player_pos.x < 0:
                player_pos.x = 0
        if keys[pygame.K_d]:
            player_pos.x += 300 * dt
            if player_pos.x > screen.get_width() - player_width:
                player_pos.x = screen.get_width() - player_width

        # Ctrl joueur 2 (multi uniquement)
        if game_mode == "multi":
            if keys[pygame.K_LEFT]:
                player2_pos.x -= 300 * dt
                if player2_pos.x < 0:
                    player2_pos.x = 0
            if keys[pygame.K_RIGHT]:
                player2_pos.x += 300 * dt
                if player2_pos.x > screen.get_width() - player_width:
                    player2_pos.x = screen.get_width() - player_width

    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = clock.tick(60) / 900

pygame.quit()