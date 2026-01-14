import pygame
import random
import sys
from enum import Enum

# Initialize Pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
GRID_SIZE = 20

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)

class Direction(Enum):
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)

class SnakeGame:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.reset_game()

    def reset_game(self):
        # Snake starts in the middle
        self.snake = [(SCREEN_WIDTH // (2 * GRID_SIZE), SCREEN_HEIGHT // (2 * GRID_SIZE))]
        self.direction = Direction.RIGHT
        self.next_direction = Direction.RIGHT
        self.food = self.spawn_food()
        self.score = 0

    def spawn_food(self):
        while True:
            x = random. randint(0, (SCREEN_WIDTH // GRID_SIZE) - 1)
            y = random.randint(0, (SCREEN_HEIGHT // GRID_SIZE) - 1)
            if (x, y) not in self.snake:
                return (x, y)

    def handle_input(self):
        for event in pygame.event.get():
            if event. type == pygame.QUIT: 
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and self.direction != Direction.DOWN: 
                    self.next_direction = Direction.UP
                elif event.key == pygame.K_DOWN and self.direction != Direction.UP:
                    self. next_direction = Direction.DOWN
                elif event.key == pygame. K_LEFT and self.direction != Direction.RIGHT:
                    self.next_direction = Direction.LEFT
                elif event.key == pygame.K_RIGHT and self.direction != Direction.LEFT:
                    self.next_direction = Direction. RIGHT
        return True

    def update(self):
        self.direction = self.next_direction
        
        # Calculate new head position
        head_x, head_y = self.snake[0]
        dx, dy = self.direction.value
        new_head = (head_x + dx, head_y + dy)

        # Check wall collision
        if (new_head[0] < 0 or new_head[0] >= SCREEN_WIDTH // GRID_SIZE or
            new_head[1] < 0 or new_head[1] >= SCREEN_HEIGHT // GRID_SIZE):
            return False

        # Check self collision
        if new_head in self.snake:
            return False

        # Add new head
        self.snake.insert(0, new_head)

        # Check food collision
        if new_head == self.food:
            self.score += 10
            self.food = self.spawn_food()
        else:
            self.snake.pop()

        return True

    def draw(self):
        self.screen.fill(BLACK)

        # Draw snake
        for segment in self.snake:
            pygame.draw.rect(self.screen, GREEN, 
                           (segment[0] * GRID_SIZE, segment[1] * GRID_SIZE, 
                            GRID_SIZE - 1, GRID_SIZE - 1))

        # Draw food
        pygame.draw.rect(self.screen, RED,
                        (self.food[0] * GRID_SIZE, self.food[1] * GRID_SIZE,
                         GRID_SIZE - 1, GRID_SIZE - 1))

        # Draw score
        score_text = self. font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))

        pygame.display.flip()

    def game_over(self):
        self.screen.fill(BLACK)
        game_over_text = self.font.render("GAME OVER!", True, RED)
        final_score_text = self.font.render(f"Final Score: {self.score}", True, WHITE)
        restart_text = pygame.font.Font(None, 24).render("Press SPACE to restart or ESC to quit", True, YELLOW)
        
        self. screen.blit(game_over_text, 
                        (SCREEN_WIDTH // 2 - game_over_text.get_width() // 2,
                         SCREEN_HEIGHT // 2 - 60))
        self.screen.blit(final_score_text,
                        (SCREEN_WIDTH // 2 - final_score_text.get_width() // 2,
                         SCREEN_HEIGHT // 2))
        self.screen.blit(restart_text,
                        (SCREEN_WIDTH // 2 - restart_text.get_width() // 2,
                         SCREEN_HEIGHT // 2 + 60))
        pygame.display.flip()

    def run(self):
        running = True
        game_active = True

        while running:
            if not self.handle_input():
                running = False

            if game_active:
                if not self.update():
                    game_active = False

                self.draw()
            else:
                self.game_over()
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False
                    if event.type == pygame.KEYDOWN:
                        if event. key == pygame.K_SPACE:
                            self.reset_game()
                            game_active = True
                        elif event.key == pygame.K_ESCAPE:
                            running = False

            self.clock.tick(10)  # 10 FPS for snake movement

        pygame.quit()
        sys.exit()

if __name__ == "__main__": 
    game = SnakeGame()
    game.run()