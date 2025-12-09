import threading
import numpy as np
import sounddevice as sd


class AudioProcessor:
    """Capture audio from the default microphone and expose analysis helpers."""

    def __init__(self, samplerate: int = 44100, blocksize: int = 1024):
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

    def _audio_callback(self, indata, frames, time, status):
        if status:
            print(f"Audio callback status: {status}")
        mono = indata[:, 0]
        with self._lock:
            self._latest_block = np.copy(mono)

    def start(self):
        self.stream.start()

    def stop(self):
        self.stream.stop()
        self.stream.close()

    def latest_audio(self) -> np.ndarray:
        with self._lock:
            return np.copy(self._latest_block)

    def current_volume(self) -> float:
        data = self.latest_audio()
        rms = np.sqrt(np.mean(np.square(data)))
        return float(rms)

    def frequency_spectrum(self) -> np.ndarray:
        data = self.latest_audio()
        windowed = data * np.hanning(len(data))
        spectrum = np.abs(np.fft.rfft(windowed))
        return spectrum
