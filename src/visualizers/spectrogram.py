import numpy as np
import pygame

from .base import BaseVisualizer


class RollingSpectrogramVisualizer(BaseVisualizer):
    name = "Rolling Spectrogram"

    def __init__(self, history: int = 400):
        self.history = history
        self.buffer = []

    def draw(self, surface: pygame.Surface, audio: np.ndarray, spectrum: np.ndarray, volume: float, dt: float) -> None:
        surface.fill((6, 6, 10))
        height = surface.get_height()
        normalized = spectrum / (np.max(spectrum) + 1e-6) if spectrum.size else np.zeros(1)
        self.buffer.append(normalized)
        if len(self.buffer) > self.history:
            self.buffer.pop(0)

        image_height = 240
        image_width = len(self.buffer)
        if image_width <= 1:
            return
        img = np.zeros((image_height, image_width, 3), dtype=np.uint8)
        for x, column in enumerate(self.buffer):
            resized = np.interp(np.linspace(0, len(column) - 1, image_height), np.arange(len(column)), column)
            hue = 0.65 - resized * 0.35
            sat = 0.6 + resized * 0.4
            val = 0.25 + resized * 0.75
            colors = np.array([self._hsv_to_rgb(h, s, v) for h, s, v in zip(hue, sat, val)], dtype=np.uint8)
            img[:, x, :] = colors
        pygame_surface = pygame.surfarray.make_surface(np.flipud(img))
        scaled = pygame.transform.scale(pygame_surface, (surface.get_width(), image_height))
        surface.blit(scaled, (0, height - image_height))
        self._draw_grid(surface, volume)

    def _draw_grid(self, surface: pygame.Surface, volume: float) -> None:
        width, height = surface.get_size()
        for x in range(0, width, 60):
            pygame.draw.line(surface, (24, 24, 32), (x, 0), (x, height - 240))
        beat_height = int(volume * 140)
        pygame.draw.rect(surface, (255, 120, 60), (0, 0, width, beat_height))

    @staticmethod
    def _hsv_to_rgb(h: float, s: float, v: float) -> tuple[int, int, int]:
        import colorsys

        r, g, b = colorsys.hsv_to_rgb(h % 1.0, max(0, min(1, s)), max(0, min(1, v)))
        return int(r * 255), int(g * 255), int(b * 255)
