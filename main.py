import sys
import time
import pygame
from src.audio import AudioProcessor
from src.visualizers import (
    SpectrumBarsVisualizer,
    WaveformVisualizer,
    PulseCircleVisualizer,
    RollingSpectrogramVisualizer,
    ParticleBlastVisualizer,
)


def draw_header(surface: pygame.Surface, font: pygame.font.Font, current_name: str) -> None:
    text = font.render(f"Sound Visualizer - Mode: {current_name} | Switch with 1-5", True, (240, 240, 240))
    surface.blit(text, (20, 10))


def main():
    pygame.init()
    pygame.display.set_caption("Real-time Sound Visualizer")
    screen = pygame.display.set_mode((1000, 700))
    font = pygame.font.SysFont("arial", 18)
    clock = pygame.time.Clock()

    audio_processor = AudioProcessor()
    try:
        audio_processor.start()
    except Exception as exc:  # noqa: BLE001
        print(f"Failed to start audio capture: {exc}")
        sys.exit(1)

    visualizers = [
        SpectrumBarsVisualizer(),
        WaveformVisualizer(),
        PulseCircleVisualizer(),
        RollingSpectrogramVisualizer(),
        ParticleBlastVisualizer(),
    ]
    current_index = 0

    running = True
    last_time = time.time()
    while running:
        dt = clock.tick(60) / 1000.0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.unicode in {"1", "2", "3", "4", "5"}:
                current_index = int(event.unicode) - 1
            current_visualizer = visualizers[current_index]
            current_visualizer.handle_event(event)

        audio_data = audio_processor.latest_audio()
        volume = audio_processor.current_volume()
        spectrum = audio_processor.frequency_spectrum()

        current_visualizer = visualizers[current_index]
        current_visualizer.draw(screen, audio_data, spectrum, volume, dt)
        draw_header(screen, font, current_visualizer.name)

        pygame.display.flip()

    audio_processor.stop()
    pygame.quit()


if __name__ == "__main__":
    main()
