import json
from pathlib import Path

from PIL import Image

BASE = Path(r"C:\Users\29062\WorkBuddy\2026-12-07-09-10-36")
FRAMES = BASE / "matrix_gif_frames"
GIF_OUT = BASE / "生命倒计时-Matrix.gif"
PNG_OUT = BASE / "生命倒计时-Matrix-静态.png"

durations = json.loads((FRAMES / "durations.json").read_text(encoding="utf-8"))
paths = sorted(FRAMES.glob("frame_*.png"))
assert len(paths) == len(durations), (len(paths), len(durations))

size = (960, 540)
imgs = [Image.open(p).convert("RGB").resize(size, Image.Resampling.LANCZOS) for p in paths]

# 全帧共用一套调色板，避免 GIF 播放时颜色闪烁
palette_src = imgs[len(imgs) // 2].quantize(colors=256, method=Image.Quantize.MEDIANCUT)
frames = [im.quantize(palette=palette_src, dither=Image.Dither.FLOYDSTEINBERG) for im in imgs]

frames[0].save(
    GIF_OUT,
    save_all=True,
    append_images=frames[1:],
    duration=durations,
    loop=0,
    optimize=True,
    disposal=2,
)

imgs[0].save(PNG_OUT, optimize=True)

print("GIF:", GIF_OUT, GIF_OUT.stat().st_size // 1024, "KB")
print("PNG:", PNG_OUT, PNG_OUT.stat().st_size // 1024, "KB")
print("frames:", len(frames), "total duration:", sum(durations), "ms")
