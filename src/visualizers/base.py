import pygame
from typing import Protocol
import numpy as np


class Visualizer(Protocol):
    name: str

    def draw(self, surface: pygame.Surface, audio: np.ndarray, spectrum: np.ndarray, volume: float, dt: float) -> None:
        ...

    def handle_event(self, event: pygame.event.Event) -> None:
        ...


class BaseVisualizer:
    name = "base"

    def handle_event(self, event: pygame.event.Event) -> None:
        return None
