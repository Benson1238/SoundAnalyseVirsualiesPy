import numpy as np
import pygame

from .base import BaseVisualizer


class SpectrumBarsVisualizer(BaseVisualizer):
    name = "Spectrum Bars"

    def draw(self, surface: pygame.Surface, audio: np.ndarray, spectrum: np.ndarray, volume: float, dt: float) -> None:
        surface.fill((10, 10, 30))
        width, height = surface.get_size()
        bar_count = 80
        bins = np.linspace(0, len(spectrum) - 1, bar_count).astype(int)
        max_val = np.max(spectrum) if spectrum.size else 1
        for i, b in enumerate(bins):
            amp = spectrum[b] / max_val if max_val > 0 else 0
            bar_height = int(amp * (height - 40))
            x = int(i * width / bar_count)
            bar_width = int(width / bar_count) - 2
            color = (int(100 + 155 * amp), int(50 + 100 * amp), int(200 * (1 - amp)))
            pygame.draw.rect(surface, color, (x, height - bar_height, bar_width, bar_height))
        self._draw_overlay(surface, volume)

    def _draw_overlay(self, surface: pygame.Surface, volume: float) -> None:
        width, _ = surface.get_size()
        meter_width = int(volume * 4000)
        pygame.draw.rect(surface, (30, 200, 150), (20, 20, min(meter_width, width - 40), 10))
