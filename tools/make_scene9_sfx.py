# Writes public/audio/cricket9.wav, oof9.wav and chime9.wav (Python standard library only).
# Usage, from the project root:  python tools/make_scene9_sfx.py
import math, os, struct, wave

RATE = 44100
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public", "audio")

def save(name, seconds, sample):
    os.makedirs(OUT, exist_ok=True)
    with wave.open(os.path.join(OUT, name), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b"".join(struct.pack("<h", int(32767 * max(-1, min(1, sample(i / RATE)))))
                               for i in range(int(RATE * seconds))))

def cricket(t):  # two chirps of four pulses each
    c = t % 0.7
    if c > 0.24:
        return 0
    return 0.35 * math.sin(2 * math.pi * 4300 * t) * max(0, math.sin(math.pi * (c % 0.06) / 0.04))

phase = [0.0]
def oof(t):  # original short falling grunt
    phase[0] += 2 * math.pi * (330 - 420 * t) / RATE
    env = min(1, t / 0.015) * max(0, 1 - t / 0.42) ** 1.5
    return 0.55 * env * (math.sin(phase[0]) + 0.4 * math.sin(2 * phase[0]) + 0.2 * math.sin(3 * phase[0]))

def chime(t):  # soft C major bell
    return sum(0.2 * math.sin(2 * math.pi * f * (t - d)) * math.exp(-3 * (t - d)) * min(1, (t - d) / 0.01)
               for f, d in ((1046.5, 0), (1318.5, 0.09), (1568.0, 0.18)) if t >= d) * max(0, min(1, (1.3 - t) / 0.1))

save("cricket9.wav", 1.5, cricket)
save("oof9.wav", 0.5, oof)
save("chime9.wav", 1.3, chime)
print("Wrote cricket9.wav, oof9.wav, chime9.wav")
