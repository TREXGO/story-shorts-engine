"""No-Blender showcase preview: PIL frames + original phonk synth -> MP4 via ffmpeg.

Proves the trendy layer (emotions, power colours, VFX stack, UI, word captions)
when Blender is unavailable. Not a substitute for the Blender render.
Usage: python bounce/tools/showcase_preview.py <out.mp4>
"""
import math
import os
import random
import subprocess
import sys
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W, H, FPS, DUR = 1080, 1920, 30, 12.0
FONT = os.path.join(ROOT, "assets", "fonts", "Fredoka-var.ttf")
rng = random.Random(7)


def font(size):
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_axes([700, 100])
    except Exception:
        pass
    return f


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def character(img, cx, base_y, scale, body, hair, face_name, glow=None):
    """Blocky avatar: legs, torso, arms, head with emotion face texture, anime hair spikes."""
    d = ImageDraw.Draw(img, "RGBA")
    u = scale
    if glow:
        g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        gd = ImageDraw.Draw(g)
        for i in range(26):
            a = rng.uniform(-0.5, 0.5)
            x = cx + math.sin(a) * 190 * u
            top = base_y - rng.uniform(520, 860) * u
            gd.polygon([(x - 42 * u, base_y), (x + 42 * u, base_y), (x, top)],
                       fill=hexrgb(glow) + (150,))
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(16)))
        d = ImageDraw.Draw(img, "RGBA")
    leg_y = base_y - 300 * u
    d.rectangle([cx - 105 * u, leg_y, cx - 12 * u, base_y], fill=(38, 42, 58, 255))
    d.rectangle([cx + 12 * u, leg_y, cx + 105 * u, base_y], fill=(38, 42, 58, 255))
    d.rectangle([cx - 150 * u, leg_y - 330 * u, cx + 150 * u, leg_y], fill=hexrgb(body) + (255,))
    d.rectangle([cx - 235 * u, leg_y - 320 * u, cx - 155 * u, leg_y - 40 * u], fill=hexrgb(body) + (255,))
    d.rectangle([cx + 155 * u, leg_y - 320 * u, cx + 235 * u, leg_y - 40 * u], fill=hexrgb(body) + (255,))
    hy = leg_y - 330 * u
    d.rounded_rectangle([cx - 145 * u, hy - 290 * u, cx + 145 * u, hy], 36 * u, fill=(245, 205, 150, 255))
    face = Image.open(os.path.join(ROOT, "assets", "generated", "faces", face_name + ".png")).convert("RGBA")
    fw = int(300 * u)
    face = face.resize((fw, fw))
    img.alpha_composite(face, (int(cx - fw / 2), int(hy - 300 * u)))
    d = ImageDraw.Draw(img, "RGBA")
    for i in range(9):  # anime hair spikes
        x = cx - 150 * u + i * 37 * u
        d.polygon([(x, hy - 250 * u), (x + 44 * u, hy - 250 * u),
                   (x + rng.uniform(-6, 40) * u, hy - rng.uniform(360, 470) * u)],
                  fill=hexrgb(hair) + (255,))
    d.rectangle([cx - 150 * u, hy - 300 * u, cx + 150 * u, hy - 238 * u], fill=hexrgb(hair) + (255,))


def ui(img, cx, y, text, color):
    d = ImageDraw.Draw(img, "RGBA")
    f = font(54)
    tw = d.textlength(text, font=f)
    d.rounded_rectangle([cx - tw / 2 - 30, y - 48, cx + tw / 2 + 30, y + 48], 22,
                        fill=(8, 12, 24, 215), outline=hexrgb(color) + (255,), width=5)
    d.text((cx, y), text, font=f, anchor="mm", fill=hexrgb(color) + (255,))


def caption(img, word, emph=False):
    d = ImageDraw.Draw(img, "RGBA")
    f = font(150 if emph else 118)
    d.text((W / 2, H * 0.62), word, font=f, anchor="mm",
           fill=(250, 204, 21, 255) if emph else (255, 255, 255, 255),
           stroke_width=14, stroke_fill=(0, 0, 0, 255))


def speed_lines(img, cx, cy, color="#ffffff"):
    d = ImageDraw.Draw(img, "RGBA")
    for i in range(30):
        a = 2 * math.pi * i / 30 + rng.uniform(-0.05, 0.05)
        r0, r1 = 330, rng.uniform(560, 820)
        d.line([cx + math.cos(a) * r0, cy + math.sin(a) * r0,
                cx + math.cos(a) * r1, cy + math.sin(a) * r1],
               fill=hexrgb(color) + (200,), width=7)


def ring(img, cx, cy, r, color, width=16):
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse([cx - r, cy - r * 0.32, cx + r, cy + r * 0.32],
              outline=hexrgb(color) + (235,), width=width)


SCENES = [  # (until, caption, emph)
    (2.0, "weakest", True), (4.0, "laughed", False), (6.0, "fire", True),
    (8.0, "warning", True), (10.0, "shadow", True), (12.0, "SHADOW", True),
]


def frame(t):
    img = Image.new("RGBA", (W, H), (10, 12, 28, 255))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):  # dungeon gradient
        c = int(10 + 26 * y / H)
        d.line([(0, y), (W, y)], fill=(c // 2, c // 2, c + 18, 255))
    for x in range(0, W, 180):  # stone pillars
        d.rectangle([x, 0, x + 90, H], fill=(26, 28, 44, 255))
    d.rectangle([0, 1480, W, H], fill=(20, 22, 36, 255))
    if t < 2:
        character(img, 540, 1450, 1.0, "#23283d", "#15161f", "worried")
        ui(img, 540, 330, "[E-RANK]", "#ef4444")
    elif t < 4:
        character(img, 350, 1450, 0.95, "#23283d", "#15161f", "sad")
        character(img, 740, 1450, 1.0, "#7c2d12", "#f59e0b", "laugh")
        ui(img, 740, 330, "[B-RANK]", "#38bdf8")
    elif t < 6:
        character(img, 300, 1450, 1.0, "#7c2d12", "#f59e0b", "determined", glow="#ff5a1f")
        character(img, 800, 1450, 1.35, "#3f3f46", "#27272a", "glow_eye_amber")
        u = (t - 4) / 2
        fx = 430 + u * 300
        g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        gd = ImageDraw.Draw(g)
        gd.ellipse([fx - 120, 760, fx + 120, 1000], fill=(255, 90, 31, 200))
        gd.ellipse([fx - 55, 825, fx + 55, 935], fill=(255, 255, 255, 255))
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(18)))
        speed_lines(img, 800, 880, "#ffb020")
    elif t < 8:
        character(img, 380, 1450, 0.95, "#134e4a", "#ec4899", "fear", glow="#7ee787")
        character(img, 800, 1450, 1.35, "#3f3f46", "#27272a", "glow_eye_amber")
        for j in range(3):
            ring(img, 380, 1420 - j * 130, 210 + j * 55 + 26 * math.sin(t * 6 + j), "#7ee787", 10)
        ui(img, 540, 300, "WARNING: RANK ???", "#ef4444")
    elif t < 10:
        character(img, 540, 1450, 1.05, "#23283d", "#15161f", "determined")
        ui(img, 540, 300, "ACCEPT? YES / NO", "#38bdf8")
        ring(img, 540, 1450, 260 + 40 * math.sin(t * 8), "#38bdf8", 12)
    else:
        u = (t - 10) / 2
        character(img, 540, 1450, 1.1, "#111827", "#0ea5e9", "glow_eye", glow="#38bdf8")
        ring(img, 540, 1450, 200 + u * 620, "#38bdf8", 20)
        ring(img, 540, 1450, 120 + u * 430, "#ffffff", 10)
        speed_lines(img, 540, 820, "#38bdf8")
        ui(img, 540, 300, "CLASS: SHADOW ???", "#38bdf8")
        if t > 11.1:
            ui(img, 540, 430, "PART 2? Comment SHADOW", "#ffffff")
    word = next(w for until, w, e in SCENES if t < until)
    emph = next(e for until, w, e in SCENES if t < until)
    caption(img, word, emph)
    return img.convert("RGB")


def audio(path):
    SR = 48000
    n = int(DUR * SR)
    out = np.zeros(n)
    rs = np.random.RandomState(7)
    bpm, beat = 126, 60 / 126
    root = [55.0, 55.0, 65.4, 49.0]
    riff = [440, 523.25, 440, 659.25, 440, 523.25, 392, 440]

    def put(x, t, g=1.0):
        i = int(t * SR)
        if i < n:
            m = min(len(x), n - i)
            out[i:i + m] += x[:m] * g

    def tone(f, dur, harm=(1, 0.5)):
        tt = np.arange(int(dur * SR)) / SR
        return sum(h * np.sin(2 * np.pi * f * (i + 1) * tt) for i, h in enumerate(harm)) * np.exp(-tt * 9)

    b = 0
    while b * beat < DUR:
        f = root[(b // 4) % 4]
        tt = np.arange(int(0.42 * SR)) / SR
        put(np.sin(2 * np.pi * np.cumsum(f * np.exp(-tt * 5) + f * 0.5) / SR) * np.exp(-tt * 7), b * beat, 0.9)
        if b % 4 in (1, 3):
            put(np.convolve(rs.randn(int(0.16 * SR)), np.ones(8) / 8, "same") * np.exp(-np.arange(int(0.16 * SR)) / SR * 22), b * beat, 0.45)
        put(tone(riff[b % 8], 0.22, (1, 0.6, 0.9)), b * beat, 0.26)
        if b % 2 == 0:
            tt = np.arange(int(0.11 * SR)) / SR
            put(np.convolve(rs.randn(len(tt)), np.ones(90) / 90, "same") * np.sin(np.pi * tt / 0.11) ** 2, (b + 0.75) * beat, 2.2)
        b += 1
    for t0, f0 in [(4.6, 160), (10.0, 110)]:  # blast / shockwave
        tt = np.arange(int(0.8 * SR)) / SR
        put(np.sin(2 * np.pi * np.cumsum(f0 * np.exp(-tt * 6) + 32) / SR) * np.exp(-tt * 4.5), t0, 1.1)
    out *= 0.8 / max(1e-9, np.abs(out).max())
    w = wave.open(path, "w")
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()


def main():
    out = sys.argv[1]
    tmp = "/tmp/showcase_frames"
    os.makedirs(tmp, exist_ok=True)
    for i in range(int(DUR * FPS)):
        frame(i / FPS).save(os.path.join(tmp, "%04d.png" % (i + 1)))
    audio("/tmp/showcase_audio.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i",
                    os.path.join(tmp, "%04d.png"), "-i", "/tmp/showcase_audio.wav",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                    "-af", "loudnorm=I=-14:TP=-1:LRA=5", "-c:a", "aac", "-b:a", "192k",
                    "-shortest", out], check=True)
    print("done ->", out)


if __name__ == "__main__":
    main()
