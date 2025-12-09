import threading
from collections import deque

import numpy as np
import sounddevice as sd


class AudioProcessor:
    """Capture audio from the default microphone and expose analysis helpers."""

    def __init__(self, samplerate: int = 44100, blocksize: int = 2048, smoothing: int = 4):
        self.samplerate = samplerate
        self.blocksize = blocksize
        self._latest_block = np.zeros(self.blocksize, dtype=np.float32)
        self._lock = threading.Lock()
        self.stream = sd.InputStream(
            channels=1,
            samplerate=self.samplerate,
            blocksize=self.blocksize,
            callback=self._audio_callback,
        )
        self.volume_history: deque[float] = deque(maxlen=max(1, smoothing))
        self.spectrum_history: deque[np.ndarray] = deque(maxlen=max(1, smoothing))

    def _audio_callback(self, indata, frames, time, status):
        if status:
            print(f"Audio callback status: {status}")
        mono = indata[:, 0]
        with self._lock:
            self._latest_block = np.copy(mono)

        # Pre-compute smoothed volume/spectrum in the callback to keep the
        # render loop lightweight and consistent.
        rms = float(np.sqrt(np.mean(np.square(mono)) + 1e-12))
        self.volume_history.append(rms)
        windowed = mono * np.hanning(len(mono))
        spec = np.abs(np.fft.rfft(windowed))
        self.spectrum_history.append(spec)

    def start(self):
        self.stream.start()

    def stop(self):
        self.stream.stop()
        self.stream.close()

    def latest_audio(self) -> np.ndarray:
        with self._lock:
            return np.copy(self._latest_block)

    def current_volume(self) -> float:
        if not self.volume_history:
            return 0.0
        return float(np.mean(self.volume_history))

    def frequency_spectrum(self) -> np.ndarray:
        if not self.spectrum_history:
            return np.zeros(self.blocksize // 2 + 1)
        stacked = np.stack(self.spectrum_history, axis=0)
        return np.mean(stacked, axis=0)
