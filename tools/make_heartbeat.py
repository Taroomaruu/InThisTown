# Generates public/audio/heartbeat.wav (lub-dub, 72 -> 86 bpm, ~7 s, 44.1 kHz mono). Deterministic: no randomness.
import math, struct, wave
SR = 44100
DUR = 7.2
N = int(SR * DUR)
buf = [0.0] * N

def thump(t0, freq, amp, decay):
    i0 = int(t0 * SR)
    for i in range(i0, min(N, i0 + int(0.35 * SR))):
        t = (i - i0) / SR
        env = math.exp(-t * decay) * min(1.0, t * 400)  # soft attack
        buf[i] += amp * env * (math.sin(2 * math.pi * freq * t) + 0.35 * math.sin(2 * math.pi * freq * 1.9 * t))

t = 0.15
while t < DUR - 0.5:
    bpm = 72 + 14 * (t / DUR)          # slowly quickening
    period = 60.0 / bpm
    thump(t, 52, 0.9, 16)               # lub
    thump(t + 0.27 * period, 44, 0.6, 18)  # dub
    t += period

peak = max(abs(x) for x in buf) or 1.0
fade = int(0.2 * SR)
for i in range(N):
    g = 0.85 / peak
    if i > N - fade: g *= (N - i) / fade
    buf[i] *= g

with wave.open("public/audio/heartbeat.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, x)) * 32767)) for x in buf))
print("wrote public/audio/heartbeat.wav")
