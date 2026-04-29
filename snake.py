import pygame
from config import BLOCK_SIZE, GREEN, WHITE


class Snake:
    def __init__(self):
        self.body = [
            [400, 300],
            [380, 300],
            [360, 300]
        ]
        self.direction = 'RIGHT'
        self.change_to = self.direction

    def change_direction(self, direction):
        if direction == 'UP' and self.direction != 'DOWN':
            self.change_to = 'UP'
        if direction == 'DOWN' and self.direction != 'UP':
            self.change_to = 'DOWN'
        if direction == 'LEFT' and self.direction != 'RIGHT':
            self.change_to = 'LEFT'
        if direction == 'RIGHT' and self.direction != 'LEFT':
            self.change_to = 'RIGHT'

    def move(self):
        self.direction = self.change_to
        
        if self.direction == 'UP':
            self.body[0][1] -= BLOCK_SIZE
        if self.direction == 'DOWN':
            self.body[0][1] += BLOCK_SIZE
        if self.direction == 'LEFT':
            self.body[0][0] -= BLOCK_SIZE
        if self.direction == 'RIGHT':
            self.body[0][0] += BLOCK_SIZE

    def grow(self):
        tail = self.body[-1].copy()
        self.body.append(tail)

    def shrink(self):
        if len(self.body) > 1:
            self.body.pop()

    def check_self_collision(self):
        head = self.body[0]
        for block in self.body[1:]:
            if head[0] == block[0] and head[1] == block[1]:
                return True
        return False

    def get_head(self):
        return self.body[0]

    def get_body(self):
        return self.body

    def draw(self, screen):
        for pos in self.body:
            pygame.draw.rect(screen, GREEN, pygame.Rect(pos[0], pos[1], BLOCK_SIZE, BLOCK_SIZE))
            pygame.draw.rect(screen, WHITE, pygame.Rect(pos[0], pos[1], BLOCK_SIZE, BLOCK_SIZE), 1)
