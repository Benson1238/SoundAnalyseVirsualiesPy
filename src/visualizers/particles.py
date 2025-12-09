import random
import math
import numpy as np
import pygame

from .base import BaseVisualizer


class Particle:
    def __init__(self, pos, velocity, color, life):
        self.pos = list(pos)
        self.velocity = list(velocity)
        self.color = color
        self.life = life

    def update(self, dt):
        self.pos[0] += self.velocity[0] * dt
        self.pos[1] += self.velocity[1] * dt
        self.life -= dt


class ParticleBlastVisualizer(BaseVisualizer):
    name = "Particle Blast"

    def __init__(self):
        self.particles: list[Particle] = []

    def _emit(self, center, volume):
        count = int(5 + volume * 300)
        for _ in range(count):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(50, 200) * (0.5 + volume * 3)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            color = (random.randint(150, 255), random.randint(50, 200), random.randint(50, 255))
            life = random.uniform(0.5, 1.5)
            self.particles.append(Particle(center, (vx, vy), color, life))

    def draw(self, surface: pygame.Surface, audio: np.ndarray, spectrum: np.ndarray, volume: float, dt: float) -> None:
        surface.fill((5, 15, 25))
        width, height = surface.get_size()
        center = (width / 2, height / 2)
        self._emit(center, volume)

        alive_particles = []
        for p in self.particles:
            p.update(dt)
            if p.life > 0:
                alive_particles.append(p)
                alpha = max(50, int(255 * (p.life / 1.5)))
                color = (*p.color[:3], alpha)
                radius = max(2, int(4 + volume * 20))
                pygame.draw.circle(surface, color, (int(p.pos[0]), int(p.pos[1])), radius)
        self.particles = alive_particles

        # Draw center pulse
        base_radius = 20 + volume * 200
        pygame.draw.circle(surface, (0, 255, 180), (int(center[0]), int(center[1])), int(base_radius), width=3)
