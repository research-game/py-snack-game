import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Game constants
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 600
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 200, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)

# Game speed
SNAKE_SPEED = 10

# Initialize screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()

# Font
font = pygame.font.Font(None, 36)
large_font = pygame.font.Font(None, 72)

def draw_grid():
    """Draw the grid lines"""
    for x in range(0, SCREEN_WIDTH, GRID_SIZE):
        pygame.draw.line(screen, (30, 30, 30), (x, 0), (x, SCREEN_HEIGHT))
    for y in range(0, SCREEN_HEIGHT, GRID_SIZE):
        pygame.draw.line(screen, (30, 30, 30), (0, y), (SCREEN_WIDTH, y))

def draw_snake(snake):
    """Draw the snake"""
    for i, segment in enumerate(snake):
        if i == 0:
            pygame.draw.rect(screen, GREEN, (segment[0], segment[1], GRID_SIZE, GRID_SIZE))
        else:
            pygame.draw.rect(screen, DARK_GREEN, (segment[0], segment[1], GRID_SIZE, GRID_SIZE))

def draw_food(food):
    """Draw the food"""
    pygame.draw.rect(screen, RED, (food[0], food[1], GRID_SIZE, GRID_SIZE))

def draw_score(score):
    """Draw the score"""
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

def generate_food(snake):
    """Generate food at random position not occupied by snake"""
    while True:
        x = random.randint(0, GRID_WIDTH - 1) * GRID_SIZE
        y = random.randint(0, GRID_HEIGHT - 1) * GRID_SIZE
        if [x, y] not in snake:
            return [x, y]

def game_over_screen(score):
    """Display game over screen"""
    screen.fill(BLACK)
    game_over_text = large_font.render("Game Over!", True, RED)
    score_text = font.render(f"Final Score: {score}", True, WHITE)
    restart_text = font.render("Press SPACE to restart", True, YELLOW)

    screen.blit(game_over_text, (SCREEN_WIDTH // 2 - game_over_text.get_width() // 2, SCREEN_HEIGHT // 2 - 80))
    screen.blit(score_text, (SCREEN_WIDTH // 2 - score_text.get_width() // 2, SCREEN_HEIGHT // 2))
    screen.blit(restart_text, (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, SCREEN_HEIGHT // 2 + 60))

    pygame.display.update()

def main():
    """Main game loop"""
    # Initialize snake
    snake = [[SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2]]
    direction = [GRID_SIZE, 0]  # Moving right
    food = generate_food(snake)
    score = 0

    running = True
    game_active = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if not game_active and event.key == pygame.K_SPACE:
                    # Restart game
                    snake = [[SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2]]
                    direction = [GRID_SIZE, 0]
                    food = generate_food(snake)
                    score = 0
                    game_active = True
                elif game_active:
                    # Change direction
                    if event.key == pygame.K_UP and direction[1] == 0:
                        direction = [0, -GRID_SIZE]
                    elif event.key == pygame.K_DOWN and direction[1] == 0:
                        direction = [0, GRID_SIZE]
                    elif event.key == pygame.K_LEFT and direction[0] == 0:
                        direction = [-GRID_SIZE, 0]
                    elif event.key == pygame.K_RIGHT and direction[0] == 0:
                        direction = [GRID_SIZE, 0]

        if game_active:
            # Move snake
            new_head = [snake[0][0] + direction[0], snake[0][1] + direction[1]]

            # Check wall collision
            if (new_head[0] < 0 or new_head[0] >= SCREEN_WIDTH or
                new_head[1] < 0 or new_head[1] >= SCREEN_HEIGHT):
                game_active = False

            # Check self collision
            if new_head in snake:
                game_active = False

            snake.insert(0, new_head)

            # Check food collision
            if new_head == food:
                score += 10
                food = generate_food(snake)
            else:
                snake.pop()

            # Draw everything
            screen.fill(BLACK)
            draw_grid()
            draw_snake(snake)
            draw_food(food)
            draw_score(score)
            pygame.display.update()

            # Control game speed
            clock.tick(SNAKE_SPEED)
        else:
            game_over_screen(score)

    pygame.quit()

if __name__ == "__main__":
    main()
