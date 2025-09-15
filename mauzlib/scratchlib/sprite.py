import pygame
import sys
import time

pygame.init()

class Sprite:
    def __init__(self, name, image_path=None, x=0, y=0):
        self.name = name
        self.x = x
        self.y = y
        self.image = pygame.image.load(image_path).convert_alpha() if image_path else None
        self.rect = self.image.get_rect() if self.image else pygame.Rect(x, y, 50, 50)
        self.messages = []

    def move(self, dx, dy):
        self.x += dx
        self.y += dy
        self.rect.topleft = (self.x, self.y)

    def go_to(self, x, y):
        self.x = x
        self.y = y
        self.rect.topleft = (self.x, self.y)

    def say(self, message):
        self.messages.append(message)
        print(f"{self.name} sagt: {message}")

    def draw(self, screen):
        if self.image:
            screen.blit(self.image, (self.x, self.y))
        else:
            pygame.draw.rect(screen, (255, 0, 0), self.rect)
        if self.messages:
            font = pygame.font.SysFont(None, 24)
            text_surf = font.render(self.messages[-1], True, (0, 0, 0))
            screen.blit(text_surf, (self.x, self.y - 20))

    def glide_to(sprite, target_x, target_y, duration=1.0, steps=60):
        """
    Bewegt einen Sprite sanft zu den Zielkoordinaten.
    
    sprite: Sprite-Objekt
    target_x, target_y: Zielkoordinaten
    duration: Dauer in Sekunden
    steps: Anzahl der Schritte (für flüssige Bewegung)
        """
        start_x = sprite.x
        start_y = sprite.y
        dx = (target_x - start_x) / steps
        dy = (target_y - start_y) / steps
        delay = duration / steps

        for _ in range(steps):
            sprite.move(dx, dy)
            time.sleep(delay)
    def wait(duration=1.0):
        time.sleep(duration)



class Stage:
    def __init__(self, width=800, height=600, bg_color=(255, 255, 255)):
        self.width = width
        self.height = height
        self.bg_color = bg_color
        self.sprites = []
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Scratchlib Stage")

    def add_sprite(self, sprite):
        self.sprites.append(sprite)
        print(f"Sprite {sprite.name} hinzugefügt")

    def broadcast(self, message):
        print(f"Broadcast: {message}")
        for sprite in self.sprites:
            sprite.say(f"Empfängt Nachricht: {message}")

    def run(self):
        clock = pygame.time.Clock()
        running = True
        while running:
            self.screen.fill(self.bg_color)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            for sprite in self.sprites:
                sprite.draw(self.screen)

            pygame.display.flip()
            clock.tick(60)

        pygame.quit()
        sys.exit()
