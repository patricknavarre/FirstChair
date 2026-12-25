"""Builds the rail hits from nothing: a struck steel tube, modelled as the sum of the ways it can ring.
Needs numpy and ffmpeg. Writes sfx/rail-1.mp3 to rail-4.mp3."""
import os
import subprocess
import numpy as np

SR = 48000
LEN = 1.4
t = np.arange(int(SR * LEN)) / SR

# How a free tube bends (first list) and how its wall flexes (second), as multiples of the lowest note
BEND = [1, 2.756, 5.404, 8.933, 13.34, 18.64]
WALL = [3.83, 4.31, 6.72, 7.55, 10.9, 12.2]


def band(x, lo, hi):
    f = np.fft.rfftfreq(len(x), 1 / SR)
    g = 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4)
    return np.fft.irfft(np.fft.rfft(x) * g, len(x))


def hit(seed, f0, where, ring, bounce):
    """f0: lowest note. where: strike point along the tube. ring: decay scale. bounce: seconds to the second touch."""
    r = np.random.default_rng(seed)
    dry = np.zeros((len(t), 2))
    for touch, (at, level) in enumerate([(0, 1), (bounce, .3), (bounce * 1.6, .11)]):
        u = np.maximum(0, t - at)
        on = (t >= at) * (1 - np.exp(-u / .00022))
        for bank, base in ((BEND, 1.0), (WALL, .62)):
            for i, m in enumerate(bank):
                f = f0 * m * (1 + r.normal(0, .006))
                if f > 15000:
                    continue
                # a strike near one of the tube's still points barely wakes that note
                a = base * (.25 + .75 * abs(np.sin(np.pi * (i + 1.5) * where))) * min(1.0, (f / 1100) ** .8) * (f / 1100) ** -.05
                decay = ring * .15 / (1 + (f / 5200) ** 1.1)
                # tubes are never quite round, so each note is a close pair that beats
                for det in (-1, 1):
                    ff = f * (1 + det * r.uniform(.0006, .0022))
                    bend = 1 + .006 * np.exp(-u / .02)
                    ph = 2 * np.pi * np.cumsum(ff * bend) / SR
                    pan = r.uniform(-.3, .3)
                    w = np.sin(ph + r.uniform(0, 6.28)) * np.exp(-u / (decay * r.uniform(.85, 1.15))) * on * a * level * .5
                    dry[:, 0] += w * (1 - pan)
                    dry[:, 1] += w * (1 + pan)
        # edge on steel: a few milliseconds of bright scrape, then the thud of the board
        n = r.normal(0, 1, len(t))
        dry += (band(n, 1800, 9000) * np.exp(-u / .0035) * on * 4.5 * level)[:, None]
        dry += (band(n, 250, 1100) * np.exp(-u / .022) * on * 1.5 * level)[:, None]
    thud = np.sin(2 * np.pi * np.cumsum(82 + 85 * np.exp(-t / .018)) / SR) * np.exp(-t / .06) * .75
    dry += thud[:, None]
    dry /= np.abs(dry).max()
    y = .6 * dry + .4 * np.tanh(dry * 3)
    # a little open air around it
    for d, g, side in ((.011, .14, 0), (.017, .12, 1), (.029, .07, 0), (.037, .06, 1)):
        k = int(d * SR)
        y[k:, side] += band(dry[:-k, 1 - side], 200, 4500) * g
    y = np.stack([band(y[:, c], 60, 9500) for c in (0, 1)], 1)
    fade = int(.35 * SR)
    y[-fade:] *= np.linspace(1, 0, fade)[:, None] ** .75
    return y


HITS = [(3, 322, .31, 1.0, .031), (8, 287, .23, 1.12, .038), (14, 351, .40, .9, .026), (21, 305, .17, 1.05, .044)]

if __name__ == '__main__':
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sfx')
    os.makedirs(out, exist_ok=True)
    for i, h in enumerate(HITS, 1):
        y = hit(*h)
        for _ in range(6):  # same loudness for all four, with the peaks rounded off
            y *= .058 / np.sqrt((y ** 2).mean())
            y = .75 * np.tanh(y / .75)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-',
                        '-c:a', 'libmp3lame', '-b:a', '192k', os.path.join(out, f'rail-{i}.mp3')],
                       input=y.astype('f4').tobytes(), check=True)
