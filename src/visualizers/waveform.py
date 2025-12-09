import numpy as np
import pygame

from .base import BaseVisualizer


class WaveformVisualizer(BaseVisualizer):
    name = "Flowing Waveform"

    def __init__(self):
        self.offset = 0.0

    def draw(self, surface: pygame.Surface, audio: np.ndarray, spectrum: np.ndarray, volume: float, dt: float) -> None:
        surface.fill((0, 0, 0))
        width, height = surface.get_size()
        self.offset += dt * 100
        points = []
        if audio.size == 0:
            return
        scaled = audio / np.max(np.abs(audio) + 1e-6)
        for x in range(width):
            idx = int((x + self.offset) % len(scaled))
            y = int(height / 2 + scaled[idx] * (height / 3))
            points.append((x, y))
        if len(points) > 1:
            for i in range(1, len(points)):
                c = (int(50 + 205 * i / width), int(120 + 80 * np.sin((i + self.offset) * 0.01)), 200)
                pygame.draw.line(surface, c, points[i - 1], points[i], 2)
        glow_radius = int(min(80, 10 + volume * 800))
        pygame.draw.circle(surface, (0, 180, 255), (width // 2, height // 2), glow_radius, width=3)
