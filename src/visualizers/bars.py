import numpy as np
import pygame

from .base import BaseVisualizer


class SpectrumBarsVisualizer(BaseVisualizer):
    name = "Spectrum Bars"

    def __init__(self):
        self._heights: np.ndarray | None = None
        self._color_phase = 0.0

    def draw(self, surface: pygame.Surface, audio: np.ndarray, spectrum: np.ndarray, volume: float, dt: float) -> None:
        surface.fill((8, 8, 18))
        width, height = surface.get_size()
        bar_count = 96
        # Logarithmic spacing to emphasize low frequencies which humans perceive more strongly.
        if spectrum.size == 0:
            return
        freq_bins = np.geomspace(1, len(spectrum), bar_count, dtype=int) - 1
        freq_bins = np.clip(freq_bins, 0, len(spectrum) - 1)
        max_val = np.max(spectrum) + 1e-6

        # Smooth bar heights to avoid jitter.
        amps = spectrum[freq_bins] / max_val
        if self._heights is None or len(self._heights) != bar_count:
            self._heights = np.zeros(bar_count, dtype=float)
        self._heights = 0.6 * self._heights + 0.4 * amps

        self._color_phase = (self._color_phase + dt * 0.5) % 1.0
        for i, amp in enumerate(self._heights):
            bar_height = int(amp ** 0.8 * (height - 80))
            x = int(i * width / bar_count)
            bar_width = int(width / bar_count) - 2
            hue = (self._color_phase + i / bar_count) % 1.0
            color = self._hsl_to_rgb(hue, 0.5, 0.6 + 0.2 * amp)
            pygame.draw.rect(surface, color, (x, height - bar_height, bar_width, bar_height), border_radius=3)

        self._draw_overlay(surface, volume)

    def _draw_overlay(self, surface: pygame.Surface, volume: float) -> None:
        width, _ = surface.get_size()
        meter_width = int(min(width - 40, volume * 5000))
        pygame.draw.rect(surface, (40, 210, 180), (20, 20, meter_width, 10), border_radius=4)
        pygame.draw.rect(surface, (80, 120, 160), (20, 38, width - 40, 2))

    @staticmethod
    def _hsl_to_rgb(h: float, s: float, l: float) -> tuple[int, int, int]:
        import colorsys

        r, g, b = colorsys.hls_to_rgb(h, l, s)
        return int(r * 255), int(g * 255), int(b * 255)
