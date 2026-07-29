"""Generate Edge Add-ons store listing images into dist/store-assets/."""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist" / "store-assets"

BG = (243, 240, 232)
INK = (28, 25, 23)
MUTED = (87, 83, 78)
TEAL = (15, 118, 110)
TEAL_SOFT = (204, 231, 227)
RED = (220, 38, 38)
WHITE = (255, 255, 255)
GREEN = (5, 150, 105)
BLUE = (37, 99, 235)
AMBER = (217, 119, 6)


def font(size: int, bold: bool = False) -> ImageFont.ImageFont:
    candidates = [
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_chart(draw: ImageDraw.ImageDraw, x0: int, y0: int, w: int, h: int) -> None:
    draw.rounded_rectangle(
        (x0, y0, x0 + w, y0 + h), radius=16, fill=WHITE, outline=(214, 211, 209), width=2
    )
    pad = 28
    left, right = x0 + pad, x0 + w - pad
    top, bottom = y0 + pad + 10, y0 + h - pad
    for i in range(4):
        y = top + (bottom - top) * i / 3
        draw.line([(left, y), (right, y)], fill=(231, 229, 228), width=1)

    event_x_ratio = 0.55
    ex = left + (right - left) * event_x_ratio
    pts = []
    n = 40
    for i in range(n):
        t = i / (n - 1)
        x = left + (ex - left) * t
        y = bottom - (bottom - top) * (0.25 + 0.35 * t + 0.05 * ((i % 7) - 3) / 3)
        pts.append((x, y))
    draw.line(pts, fill=INK, width=4)
    ey = pts[-1][1]
    r = 7
    draw.polygon([(ex, ey - r), (ex + r, ey), (ex, ey + r), (ex - r, ey)], fill=RED)
    draw.line([(ex, top), (ex, bottom)], fill=(156, 163, 175), width=2)

    colors = [BLUE, AMBER, (124, 58, 237)]
    ends = [0.85, 0.55, 0.7]
    for ci, (col, endh) in enumerate(zip(colors, ends)):
        sp = []
        for i in range(18):
            t = i / 17
            x = ex + (right - ex) * t
            y = ey - (ey - top) * (endh - 0.45) * t - ci * 6
            sp.append((x, y))
        for i in range(0, len(sp) - 1, 2):
            draw.line([sp[i], sp[i + 1]], fill=col, width=3)

    rp = []
    for i in range(16):
        t = i / 15
        x = ex + (right - ex) * t * 0.9
        y = ey - (ey - top) * 0.22 * t + 8 * t
        rp.append((x, y))
    draw.line(rp, fill=GREEN, width=4)


def make_logo() -> None:
    img = Image.new("RGB", (300, 300), BG)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((24, 24, 276, 276), radius=36, fill=TEAL_SOFT, outline=TEAL, width=4)
    d.line([(70, 190), (110, 170), (150, 150), (170, 130)], fill=INK, width=6)
    d.line([(170, 130), (210, 110), (240, 95)], fill=TEAL, width=6)
    cx, cy = 170, 130
    d.polygon([(cx, cy - 10), (cx + 10, cy), (cx, cy + 10), (cx - 10, cy)], fill=RED)
    d.text((52, 48), "SRC", font=font(42, True), fill=TEAL)
    img.save(OUT / "logo-300.png")


def make_small_promo() -> None:
    img = Image.new("RGB", (440, 280), BG)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, 12, 280), fill=TEAL)
    d.text((28, 28), "ScenarioReplayChart", font=font(22, True), fill=INK)
    d.text((28, 62), "Launcher", font=font(36, True), fill=TEAL)
    d.text((28, 115), "Grab a ticker on Yahoo or", font=font(16), fill=MUTED)
    d.text((28, 138), "TradingView → open local replay.", font=font(16), fill=MUTED)
    d.text((28, 180), "Study / replay only", font=font(14, True), fill=MUTED)
    d.text((28, 205), "Not investment advice", font=font(14), fill=MUTED)
    d.rounded_rectangle((320, 70, 410, 160), radius=18, fill=TEAL_SOFT, outline=TEAL, width=3)
    d.line([(335, 140), (355, 125), (375, 110)], fill=INK, width=4)
    d.line([(375, 110), (395, 95)], fill=TEAL, width=4)
    d.polygon([(375, 100), (383, 110), (375, 120), (367, 110)], fill=RED)
    img.save(OUT / "promo-small-440x280.png")


def make_large_promo() -> None:
    img = Image.new("RGB", (1400, 560), BG)
    d = ImageDraw.Draw(img)
    for i in range(560):
        mix = i / 560
        col = (
            int(BG[0] * (1 - mix * 0.15) + TEAL_SOFT[0] * mix * 0.15),
            int(BG[1] * (1 - mix * 0.2) + TEAL_SOFT[1] * mix * 0.2),
            int(BG[2] * (1 - mix * 0.15) + TEAL_SOFT[2] * mix * 0.15),
        )
        d.line([(0, i), (1400, i)], fill=col)
    d.rectangle((0, 0, 18, 560), fill=TEAL)
    d.text((64, 90), "ScenarioReplayChart Launcher", font=font(54, True), fill=INK)
    d.text((64, 170), "Open tickers into your local replay study app.", font=font(28), fill=MUTED)
    d.text(
        (64, 220),
        "Event projections vs realized price — not forecasts.",
        font=font(22),
        fill=MUTED,
    )
    chips = ["Yahoo / TradingView", "Deep link", "Local app"]
    x = 64
    for chip in chips:
        bbox = d.textbbox((0, 0), chip, font=font(18, True))
        tw = bbox[2] - bbox[0]
        d.rounded_rectangle(
            (x, 290, x + tw + 28, 340),
            radius=10,
            fill=WHITE,
            outline=(214, 211, 209),
            width=2,
        )
        d.text((x + 14, 302), chip, font=font(18, True), fill=TEAL)
        x += tw + 44
    d.text(
        (64, 420),
        "Educational / retrospective companion. No broker trading.",
        font=font(18),
        fill=MUTED,
    )
    draw_chart(d, 780, 80, 560, 400)
    img.save(OUT / "promo-large-1400x560.png")


def make_screenshot_1() -> None:
    img = Image.new("RGB", (1280, 800), (250, 248, 244))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, 1280, 56), fill=(39, 39, 42))
    d.ellipse((18, 20, 34, 36), fill=(248, 113, 113))
    d.ellipse((42, 20, 58, 36), fill=(250, 204, 21))
    d.ellipse((66, 20, 82, 36), fill=(74, 222, 128))
    d.rounded_rectangle((110, 14, 900, 42), radius=8, fill=(63, 63, 70))
    d.text((124, 18), "finance.yahoo.com/quote/SPY", font=font(16), fill=(212, 212, 216))
    d.text((48, 90), "SPY", font=font(40, True), fill=INK)
    d.text((48, 140), "SPDR S&P 500 ETF Trust", font=font(20), fill=MUTED)
    d.rounded_rectangle((48, 190, 820, 520), radius=12, fill=WHITE, outline=(214, 211, 209), width=2)
    d.text((72, 210), "Quote chart (page context)", font=font(16), fill=MUTED)
    pts = []
    for i in range(30):
        x = 80 + i * 24
        y = 420 - (i * 4 + (i % 5) * 8)
        pts.append((x, y))
    d.line(pts, fill=TEAL, width=3)

    d.rounded_rectangle((860, 100, 1220, 520), radius=14, fill=BG, outline=TEAL, width=3)
    d.text((890, 124), "ScenarioReplayChart", font=font(20, True), fill=INK)
    d.text((890, 152), "Launcher · replay / study only", font=font(14), fill=MUTED)
    d.text((890, 200), "Symbol", font=font(13, True), fill=MUTED)
    d.rounded_rectangle((890, 222, 1190, 262), radius=8, fill=WHITE, outline=(214, 211, 209), width=2)
    d.text((904, 230), "SPY", font=font(18, True), fill=INK)
    d.text((890, 280), "Detected from url: SPY", font=font(13), fill=MUTED)
    d.rounded_rectangle((890, 320, 1190, 370), radius=8, fill=TEAL)
    d.text((960, 332), "Open replay", font=font(18, True), fill=WHITE)
    d.rounded_rectangle((890, 386, 1190, 430), radius=8, outline=(214, 211, 209), width=2)
    d.text((980, 398), "Settings", font=font(16), fill=INK)
    d.text((890, 460), "Not investment advice. Opens local app.", font=font(12), fill=MUTED)
    d.rectangle((0, 720, 1280, 800), fill=TEAL)
    d.text(
        (48, 744),
        "1) Detect ticker on Yahoo / TradingView   2) Open local ScenarioReplayChart deep link",
        font=font(20, True),
        fill=WHITE,
    )
    img.save(OUT / "screenshot-1-1280x800.png")


def make_screenshot_2() -> None:
    img = Image.new("RGB", (1280, 800), BG)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, 1280, 56), fill=(39, 39, 42))
    d.rounded_rectangle((110, 14, 700, 42), radius=8, fill=(63, 63, 70))
    d.text((124, 18), "localhost:8501/?symbol=SPY", font=font(16), fill=(212, 212, 216))
    d.text((40, 80), "ScenarioReplayChart", font=font(32, True), fill=INK)
    d.text(
        (40, 124),
        "Event-time projections vs realized price — replay / study tool",
        font=font(16),
        fill=MUTED,
    )
    d.rounded_rectangle(
        (40, 160, 1240, 210), radius=8, fill=(219, 234, 254), outline=(147, 197, 253), width=1
    )
    d.text(
        (56, 174),
        "Educational only — not investment advice. No broker / autotrading.",
        font=font(15),
        fill=(30, 64, 175),
    )
    draw_chart(d, 40, 230, 860, 480)
    d.rounded_rectangle((920, 230, 1240, 710), radius=12, fill=WHITE, outline=(214, 211, 209), width=2)
    d.text((940, 250), "Scenario vs realized", font=font(18, True), fill=INK)
    d.text((940, 290), "Closest: Trend continuation", font=font(15, True), fill=GREEN)
    rows = [("Trend continuation", True), ("Vol expansion (ATR)", False), ("Mean reversion", False)]
    y = 340
    for name, closest in rows:
        d.text((940, y), name, font=font(14), fill=INK)
        if closest:
            d.text((1140, y), "closest", font=font(13, True), fill=TEAL)
        y += 36
    d.text((940, 480), "RMSE / MAE / MAPE", font=font(14, True), fill=MUTED)
    d.text((940, 510), "Retrospective path proximity,", font=font(13), fill=MUTED)
    d.text((940, 532), "not predictive skill.", font=font(13), fill=MUTED)
    d.rectangle((0, 740, 1280, 800), fill=TEAL)
    d.text(
        (40, 758),
        "Deep link opens the local replay app with symbol + event settings",
        font=font(18, True),
        fill=WHITE,
    )
    img.save(OUT / "screenshot-2-1280x800.png")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    make_logo()
    make_small_promo()
    make_large_promo()
    make_screenshot_1()
    make_screenshot_2()
    print("wrote:", sorted(p.name for p in OUT.glob("*.png")))


if __name__ == "__main__":
    main()
