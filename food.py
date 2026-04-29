import pygame
import random
from config import BLOCK_SIZE, SCREEN_WIDTH, SCREEN_HEIGHT, RED


class Food:
    def __init__(self):
        self.position = [0, 0]
        self.spawn()

    def spawn(self, snake_body=None):
        max_x = SCREEN_WIDTH // BLOCK_SIZE - 1
        max_y = SCREEN_HEIGHT // BLOCK_SIZE - 1
        
        while True:
            x = random.randint(0, max_x) * BLOCK_SIZE
            y = random.randint(0, max_y) * BLOCK_SIZE
            new_pos = [x, y]
            
            if snake_body is None:
                self.position = new_pos
                break
            
            collision = False
            for block in snake_body:
                if new_pos[0] == block[0] and new_pos[1] == block[1]:
                    collision = True
                    break
            
            if not collision:
                self.position = new_pos
                break

    def get_position(self):
        return self.position

    def draw(self, screen):
        pygame.draw.rect(screen, RED, pygame.Rect(
            self.position[0], self.position[1], BLOCK_SIZE, BLOCK_SIZE
        ))
