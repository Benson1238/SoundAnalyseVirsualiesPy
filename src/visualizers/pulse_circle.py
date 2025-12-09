import numpy as np
import pygame

from .base import BaseVisualizer


class PulseCircleVisualizer(BaseVisualizer):
    name = "Pulse Circle"

    def __init__(self):
        self.angle = 0.0

    def draw(self, surface: pygame.Surface, audio: np.ndarray, spectrum: np.ndarray, volume: float, dt: float) -> None:
        surface.fill((15, 5, 25))
        width, height = surface.get_size()
        center = (width // 2, height // 2)
        radius = int(80 + volume * 400)
        color_shift = int(min(255, 80 + volume * 900))
        pygame.draw.circle(surface, (color_shift, 50, 200 - color_shift // 2), center, radius, width=4)

        self.angle = (self.angle + dt * 2 * np.pi) % (2 * np.pi)
        petal_count = 32
        for i in range(petal_count):
            theta = self.angle + i * (2 * np.pi / petal_count)
            offset = int(volume * 200 + 40)
            outer_radius = radius + offset
            x = int(center[0] + outer_radius * np.cos(theta))
            y = int(center[1] + outer_radius * np.sin(theta))
            inner_radius = int(max(10, offset * 0.4))
            pygame.draw.circle(surface, (200, 150, 255), (x, y), inner_radius)
