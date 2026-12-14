# Synthesizes the two Scene 8 sounds. Standard library only. Run from the project root.
import math, random, struct, wave

RATE = 44100

def save(path, samples):
    peak = max(abs(s) for s in samples) or 1
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b"".join(struct.pack("<h", int(s / peak * 0.89 * 32767)) for s in samples))

def clunk(seconds=1.4):
    random.seed(8)
    out, low = [0.0] * int(RATE * seconds), 0.0
    for start, gain in ((0.0, 0.6), (0.22, 1.0)):  # bolt, then the heavy latch
        for i in range(int(start * RATE), len(out)):
            t = i / RATE - start
            low += 0.12 * (random.uniform(-1, 1) - low)
            thud = math.sin(2 * math.pi * (58 * t + 20 * (1 - math.exp(-t * 18)) / 18)) * math.exp(-t * 6)
            ring = sum(math.sin(2 * math.pi * f * t) for f in (311, 517, 842)) * 0.12 * math.exp(-t * 9)
            out[i] += gain * (thud + ring + 1.8 * low * math.exp(-t * 30))
    return out

def choir(seconds=4.5):
    out = [0.0] * int(RATE * seconds)
    # C major, three slightly detuned voices per note, soft "ah" harmonics
    for note in (261.63, 329.63, 392.0, 523.25, 659.25):
        for detune, rate in ((-0.004, 4.6), (0.0, 5.2), (0.005, 5.7)):
            f = note * (1 + detune)
            for i in range(len(out)):
                t = i / RATE
                ph = 2 * math.pi * f * t + 0.004 * f / rate * math.sin(2 * math.pi * rate * t)
                out[i] += math.sin(ph) + 0.45 * math.sin(2 * ph) + 0.25 * math.sin(3 * ph)
    for i in range(len(out)):
        t = i / RATE
        out[i] *= min(1.0, t / 1.1) * min(1.0, (seconds - t) / 1.4)
    return out

save("public/audio/vault_clunk.wav", clunk())
save("public/audio/vault_choir.wav", choir())
