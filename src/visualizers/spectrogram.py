import numpy as np
import pygame

from .base import BaseVisualizer


class RollingSpectrogramVisualizer(BaseVisualizer):
    name = "Rolling Spectrogram"

    def __init__(self, history: int = 400):
        self.history = history
        self.buffer = []

    def draw(self, surface: pygame.Surface, audio: np.ndarray, spectrum: np.ndarray, volume: float, dt: float) -> None:
        surface.fill((0, 0, 0))
        height = surface.get_height()
        if spectrum.size:
            normalized = spectrum / (np.max(spectrum) + 1e-6)
        else:
            normalized = np.zeros(1)
        self.buffer.append(normalized)
        if len(self.buffer) > self.history:
            self.buffer.pop(0)
        # Create image
        image_height = 200
        image_width = len(self.buffer)
        if image_width <= 1:
            return
        img = np.zeros((image_height, image_width, 3), dtype=np.uint8)
        for x, column in enumerate(self.buffer):
            resized = np.interp(np.linspace(0, len(column) - 1, image_height), np.arange(len(column)), column)
            colors = np.stack(
                [resized * 255, 255 - resized * 200, 150 + resized * 100],
                axis=-1,
            )
            img[:, x, :] = colors
        pygame_surface = pygame.surfarray.make_surface(np.flipud(img))
        scaled = pygame.transform.scale(pygame_surface, (surface.get_width(), image_height))
        surface.blit(scaled, (0, height - image_height))
        self._draw_grid(surface, volume)

    def _draw_grid(self, surface: pygame.Surface, volume: float) -> None:
        width, height = surface.get_size()
        for x in range(0, width, 50):
            pygame.draw.line(surface, (30, 30, 30), (x, 0), (x, height - 200))
        beat_height = int(volume * 100)
        pygame.draw.rect(surface, (255, 100, 0), (0, 0, width, beat_height))
