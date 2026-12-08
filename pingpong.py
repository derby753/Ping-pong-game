import pygame

pygame.init()

# Game Window
WIDTH = 900
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong")

clock = pygame.time.Clock()

# Players
player1 = pygame.Rect(120, 280, 20, 80)
player2 = pygame.Rect(760, 280, 20, 80)

player_speed = 6

# Ball
ball = pygame.Rect(434, 284, 32, 32)
ball_speed_x = 5
ball_speed_y = 5

# Colors
BG = (20, 20, 30)
WHITE = (255, 255, 255)
YELLOW = (255, 220, 100)

# Score1
score1 = 0
score2 = 0

font = pygame.font.Font(None, 50)

running = True

while running:
    clock.tick(60)

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Control
    keys = pygame.key.get_pressed()

    if keys[pygame.K_w] and player1.top > 100:
        player1.y -= player_speed

    if keys[pygame.K_s] and player1.bottom < 500:
        player1.y += player_speed

    if keys[pygame.K_UP] and player2.top > 100:
        player2.y -= player_speed

    if keys[pygame.K_DOWN] and player2.bottom < 500:
        player2.y += player_speed

    # Movement of the ball
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    # Collision with walls
    if ball.top <= 120 or ball.bottom >= 480:
        ball_speed_y *= -1

    # Collision with rackets
    if ball.colliderect(player1) and ball_speed_x < 0:
        ball_speed_x *= -1

    if ball.colliderect(player2) and ball_speed_x > 0:
        ball_speed_x *= -1

    # Goal
    if ball.left <= 100:
        score2 += 1
        ball.center = (450, 300)
        ball_speed_x *= -1

    if ball.right >= 800:
        score1 += 1
        ball.center = (450, 300)
        ball_speed_x *= -1

    # Drawing
    screen.fill(BG)

    # Walls
    pygame.draw.rect(screen, WHITE, (100, 100, 700, 20))
    pygame.draw.rect(screen, WHITE, (100, 480, 700, 20))

    # Players and the ball
    pygame.draw.rect(screen, YELLOW, player1)
    pygame.draw.rect(screen, YELLOW, player2)
    pygame.draw.ellipse(screen, WHITE, ball)

    # Score2
    text = font.render(
        f"{score1} : {score2}", True, WHITE
    )
    screen.blit(text, (400, 35))

    pygame.display.flip()

pygame.quit()
