# Real-time Sound Visualizer

A Python application that captures microphone audio in real time and renders five distinct visualizations. Each mode reacts to live sound (speech, music, ambient noise) and can be switched instantly while the program is running.

## Requirements
- Python 3.10+
- A working microphone and audio input permissions
- System packages for [PortAudio](http://www.portaudio.com/) (needed by `sounddevice`). On Debian/Ubuntu: `sudo apt-get install libportaudio2`.

## Installation
```bash
pip install -r requirements.txt
```

## Running the visualizer
```bash
python main.py
```

The window will open and start listening to your default microphone automatically.

## Switching visualization modes
Press number keys **1–5** while the app is running:
1. Spectrum Bars
2. Flowing Waveform
3. Pulse Circle
4. Rolling Spectrogram
5. Particle Blast

Each mode uses different colors, shapes, and motion styles while responding to the incoming volume and frequency spectrum.
