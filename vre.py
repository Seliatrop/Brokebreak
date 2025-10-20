import pygame

# Initialize Pygame
pygame.init()
# Window dimensions
width = 1280
height = 720
# Background color
bg_color = (0, 0, 0)

# Create the game window
window = pygame.display.set_mode((width, height))
pygame.display.set_caption("Brick Breaker")

# Paddle dimensions
paddle_width = 100
paddle_height = 10

# Paddle color
paddle_color = (255, 255, 255)

# Paddle position
paddle_x = (width - paddle_width) // 2
paddle_y = height - 50

# Draw the paddle on the game window
pygame.draw.rect(window, paddle_color, (paddle_x, paddle_y, paddle_width, paddle_height))


# brick breaker game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Fill the background
    window.fill(bg_color)

    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                paddle_x -= 5
            elif event.key == pygame.K_RIGHT:
                paddle_x += 5
    # Draw the updated paddle position on the game window
    pygame.draw.rect(window, paddle_color, (paddle_x, paddle_y, paddle_width, paddle_height))
    # Update the display
    pygame.display.flip()
# Quit Pygame
pygame.quit()