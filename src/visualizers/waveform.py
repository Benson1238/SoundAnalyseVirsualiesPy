import numpy as np
import pygame

from .base import BaseVisualizer


class WaveformVisualizer(BaseVisualizer):
    name = "Flowing Waveform"

    def __init__(self):
        self._trail: list[tuple[int, float]] = []

    def draw(self, surface: pygame.Surface, audio: np.ndarray, spectrum: np.ndarray, volume: float, dt: float) -> None:
        surface.fill((2, 6, 14))
        width, height = surface.get_size()
        if audio.size == 0:
            return

        normalized = audio / (np.max(np.abs(audio)) + 1e-6)
        x_positions = np.linspace(0, len(normalized) - 1, width)
        resampled = np.interp(x_positions, np.arange(len(normalized)), normalized)
        center_y = height // 2
        amplitude = (height * 0.35) * (0.3 + volume * 2.5)
        waveform = center_y + resampled * amplitude

        # Draw filled ribbon for body
        points = [(x, int(y)) for x, y in enumerate(waveform)]
        ribbon = [(0, center_y)] + points + [(width - 1, center_y)]
        pygame.draw.polygon(surface, (40, 120, 220), ribbon, width=0)
        pygame.draw.lines(surface, (180, 220, 255), False, points, 2)

        # trailing highlight following loud peaks
        peak_idx = int(np.argmax(np.abs(resampled))) if resampled.size else 0
        self._trail.append((peak_idx, time := pygame.time.get_ticks()))
        self._trail = [(x, t) for (x, t) in self._trail if time - t < 400]
        for x, t in self._trail:
            alpha = 1 - (time - t) / 400
            color = (int(255 * alpha), int(150 * alpha), 255)
            pygame.draw.circle(surface, color, (x, center_y), 8, width=2)

        glow_radius = int(min(120, 10 + volume * 900))
        pygame.draw.circle(surface, (0, 200, 255), (width // 2, center_y), glow_radius, width=3)
