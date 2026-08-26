from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "assets" / "brand"
OUT.mkdir(parents=True, exist_ok=True)

GRAPHITE = "#0C0F12"
PAPER = "#F7F6F3"
BLUE = "#0F5468"
BLUE_LIGHT = "#7FBDD2"
WORDMARK_FONT = Path(r"C:\Windows\Fonts\BOD_R.TTF")
DESCRIPTOR_FONT = Path(r"C:\Windows\Fonts\arial.ttf")


def svg_text_paths(text, font_path, size, tracking, x, baseline, fill):
    font = TTFont(font_path)
    cmap = font.getBestCmap()
    glyph_set = font.getGlyphSet()
    hmtx = font["hmtx"]
    scale = size / font["head"].unitsPerEm
    current_x = x
    paths = []

    for char in text:
        glyph_name = cmap.get(ord(char))
        if glyph_name is None:
            continue
        pen = SVGPathPen(glyph_set)
        glyph_set[glyph_name].draw(pen)
        path = pen.getCommands()
        if path:
            paths.append(
                f'<path d="{path}" fill="{fill}" '
                f'transform="translate({current_x:.3f} {baseline:.3f}) '
                f'scale({scale:.6f} {-scale:.6f})"/>'
            )
        current_x += hmtx[glyph_name][0] * scale + tracking
    font.close()
    return "\n    ".join(paths), current_x


def mark_svg(x, y, size, reversed_colors=False):
    unit = size / 100
    first = BLUE_LIGHT if reversed_colors else BLUE
    second = PAPER if reversed_colors else GRAPHITE
    blue_l = "M0 0H18V54H54V72H0Z"
    dark_l = "M100 100H82V46H46V28H100Z"
    return (
        f'<g transform="translate({x} {y}) scale({unit})">'
        f'<path d="{blue_l}" fill="{first}"/>'
        f'<path d="{dark_l}" fill="{second}"/>'
        "</g>"
    )


def horizontal_svg(filename, background=None, reversed_colors=False):
    width, height = 1200, 340
    word_color = PAPER if reversed_colors else GRAPHITE
    descriptor_color = BLUE_LIGHT if reversed_colors else BLUE
    wordmark, _ = svg_text_paths(
        "LIZZANI", WORDMARK_FONT, 128, 8, 315, 188, word_color
    )
    descriptor, _ = svg_text_paths(
        "STUDIO LEGALE", DESCRIPTOR_FONT, 25, 10, 321, 255, descriptor_color
    )
    bg = f'<rect width="1200" height="340" fill="{background}"/>' if background else ""
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
  <title id="title">Studio Legale Lizzani</title>
  <desc id="desc">Marchio Lizzani con monogramma formato da due elle interconnesse</desc>
  {bg}
  {mark_svg(70, 85, 170, reversed_colors)}
  <g>
    {wordmark}
    {descriptor}
  </g>
</svg>
"""
    (OUT / filename).write_text(svg, encoding="utf-8")


def compact_svg(filename, background=None, reversed_colors=False):
    bg = f'<rect width="512" height="512" fill="{background}"/>' if background else ""
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" role="img" aria-labelledby="title desc">
  <title id="title">Lizzani</title>
  <desc id="desc">Monogramma formato da due elle interconnesse</desc>
  {bg}
  {mark_svg(106, 106, 300, reversed_colors)}
</svg>
"""
    (OUT / filename).write_text(svg, encoding="utf-8")


def draw_spaced_text(draw, xy, text, font, fill, spacing):
    x, y = xy
    for char in text:
        draw.text((x, y), char, font=font, fill=fill, anchor="la")
        box = draw.textbbox((x, y), char, font=font, anchor="la")
        x += box[2] - box[0] + spacing


def draw_mark(draw, x, y, size, reversed_colors=False):
    scale = size / 100
    first = BLUE_LIGHT if reversed_colors else BLUE
    second = PAPER if reversed_colors else GRAPHITE

    def points(raw):
        return [(x + px * scale, y + py * scale) for px, py in raw]

    draw.polygon(points([(0, 0), (18, 0), (18, 54), (54, 54), (54, 72), (0, 72)]), fill=first)
    draw.polygon(points([(100, 100), (82, 100), (82, 46), (46, 46), (46, 28), (100, 28)]), fill=second)


def png_lockup(filename, background=None, reversed_colors=False):
    image = Image.new("RGBA", (1200, 340), background or (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    draw_mark(draw, 70, 85, 170, reversed_colors)
    word_font = ImageFont.truetype(str(WORDMARK_FONT), 128)
    desc_font = ImageFont.truetype(str(DESCRIPTOR_FONT), 25)
    draw_spaced_text(
        draw, (315, 65), "LIZZANI", word_font,
        PAPER if reversed_colors else GRAPHITE, 8
    )
    draw_spaced_text(
        draw, (321, 217), "STUDIO LEGALE", desc_font,
        BLUE_LIGHT if reversed_colors else BLUE, 10
    )
    image.save(OUT / filename, optimize=True)


def preview():
    board = Image.new("RGB", (1600, 900), PAPER)
    light = Image.open(OUT / "logo-lizzani-primary.png")
    dark = Image.open(OUT / "logo-lizzani-reversed.png")
    board.paste(light.resize((1320, 374), Image.Resampling.LANCZOS), (140, 54), light.resize((1320, 374), Image.Resampling.LANCZOS))
    dark_panel = Image.new("RGB", (1600, 450), GRAPHITE)
    board.paste(dark_panel, (0, 450))
    dark_scaled = dark.resize((1060, 300), Image.Resampling.LANCZOS)
    board.paste(dark_scaled, (270, 535), dark_scaled)
    board.save(OUT / "anteprima-identita-lizzani.png", quality=94, optimize=True)


horizontal_svg("logo-lizzani-primary.svg")
horizontal_svg("logo-lizzani-reversed.svg", GRAPHITE, True)
compact_svg("monogramma-lizzani.svg")
compact_svg("monogramma-lizzani-reversed.svg", GRAPHITE, True)
png_lockup("logo-lizzani-primary.png")
png_lockup("logo-lizzani-reversed.png", GRAPHITE, True)
preview()

print(f"Creati 7 asset in {OUT}")
