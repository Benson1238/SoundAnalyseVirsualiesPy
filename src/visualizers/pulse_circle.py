import numpy as np
import pygame

from .base import BaseVisualizer


class PulseCircleVisualizer(BaseVisualizer):
    name = "Pulse Circle"

    def __init__(self):
        self.angle = 0.0

    def draw(self, surface: pygame.Surface, audio: np.ndarray, spectrum: np.ndarray, volume: float, dt: float) -> None:
        surface.fill((12, 8, 24))
        width, height = surface.get_size()
        center = (width // 2, height // 2)

        bass_energy = float(np.max(spectrum[: max(1, len(spectrum) // 12)]) / (np.max(spectrum) + 1e-6)) if spectrum.size else 0
        radius = int(90 + volume * 380)
        color_shift = int(min(255, 100 + bass_energy * 140 + volume * 700))
        pygame.draw.circle(surface, (color_shift, 80, 200), center, radius, width=5)

        self.angle = (self.angle + dt * 1.5 * np.pi) % (2 * np.pi)
        petal_count = 36
        for i in range(petal_count):
            theta = self.angle + i * (2 * np.pi / petal_count)
            offset = int(volume * 220 + 40)
            outer_radius = radius + offset + bass_energy * 60
            x = int(center[0] + outer_radius * np.cos(theta))
            y = int(center[1] + outer_radius * np.sin(theta))
            inner_radius = int(max(8, offset * 0.35))
            color = (180, 150 + int(80 * bass_energy), 255)
            pygame.draw.circle(surface, color, (x, y), inner_radius)

        # rotating frequency pointer
        dominant_idx = int(np.argmax(spectrum)) if spectrum.size else 0
        freq_ratio = dominant_idx / max(1, len(spectrum) - 1)
        needle_angle = -np.pi / 2 + freq_ratio * 2 * np.pi
        pointer_length = radius + 60
        end_pos = (
            int(center[0] + pointer_length * np.cos(needle_angle)),
            int(center[1] + pointer_length * np.sin(needle_angle)),
        )
        pygame.draw.line(surface, (255, 200, 80), center, end_pos, 3)
