import sys
import wave

import numpy as np


sample_rate = 44100
duration = float(sys.argv[1])
samples = np.zeros((round(duration * sample_rate), 2))

def pluck(start, midi, velocity, pan):
    index = round(start * sample_rate)
    length = min(round(4.4 * sample_rate), len(samples) - index)
    if length <= 0:
        return
    t = np.arange(length) / sample_rate
    freq = 440 * 2 ** ((midi - 69) / 12)
    note = np.zeros(length)
    for harmonic, amplitude, decay in [(1, 1, 1.45), (2, .22, .77),
                                        (3, .11, .48), (4, .055, .25)]:
        note += amplitude * np.sin(2 * np.pi * freq * harmonic * t) * np.exp(-t / decay)
    note *= (1 - np.exp(-t / .012)) * np.minimum(1, (length / sample_rate - t) / .09)
    stereo = note[:, None] * np.sqrt([(1 - pan) / 2, (1 + pan) / 2])
    samples[index:index + length] += velocity * stereo

beat = 60 / 69
chords = [
    (48, (55, 60, 64, 67), 74),
    (47, (55, 59, 62, 67), 71),
    (45, (52, 57, 60, 64), 72),
    (41, (53, 57, 60, 64), 69),
    (50, (53, 57, 60, 65), 72),
    (43, (55, 59, 62, 69), 74),
    (48, (55, 60, 64, 67), 76),
    (48, (55, 60, 62, 64), 72),
]
bars = max(0, int((duration - 4) // (4 * beat)))
for bar in range(bars):
    bass, voicing, melody = chords[bar % len(chords)]
    start = .4 + bar * 4 * beat
    pluck(start, bass, .18, -.27)
    for offset, pitch in zip([.0, .75, 1.5, 2.5, 3.25],
                             [voicing[0], voicing[1], voicing[2], voicing[3], voicing[1]]):
        pluck(start + offset * beat, pitch, .095, -.14 + offset * .074)
    pluck(start + (1.1 if bar % 2 else 1.9) * beat, melody, .11, .22)

cadence = min(.4, duration / 5) + bars * 4 * beat
for offset, pitch in [(0, 48), (.18, 55), (.31, 60), (.47, 64), (.7, 72)]:
    pluck(cadence + offset, pitch, .12, .06)
for delay, gain in [(0.065, .13), (.118, .09), (.176, .055)]:
    shift = round(delay * sample_rate)
    samples[shift:] += gain * samples[:-shift, ::-1].copy()

t = np.arange(len(samples)) / sample_rate
samples *= np.clip(t / 1.25, 0, 1)[:, None]
samples *= np.clip((duration - t) / 2.8, 0, 1)[:, None]
peak = np.max(np.abs(samples))
if peak > 0:
    samples *= .14 / peak
with wave.open(sys.argv[2], "wb") as output:
    output.setparams((2, 2, sample_rate, 0, "NONE", "not compressed"))
    output.writeframes((samples * 32767).astype("<i2").tobytes())
