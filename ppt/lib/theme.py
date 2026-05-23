"""Theme constants for English Grammar Friend PPT slides.

Colors match the book and webtoon for visual consistency.
"""
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

# === COLORS ===
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
IVORY = RGBColor(0xFA, 0xF8, 0xF3)
BRAND_YELLOW = RGBColor(0x92, 0x40, 0x0E)
ACCENT_YEONWOO = RGBColor(0xF5, 0xD9, 0x7A)
ACCENT_IAN = RGBColor(0x7D, 0xD3, 0xFC)
HANJA_BG = RGBColor(0x1F, 0x29, 0x37)
HANJA_FG = RGBColor(0xFE, 0xF3, 0xC7)
ENGLISH_NAVY = RGBColor(0x1E, 0x40, 0xAF)
KOREAN_GRAY = RGBColor(0x6B, 0x72, 0x80)
MISTAKE_RED = RGBColor(0xB9, 0x1C, 0x1C)
RIGHT_GREEN = RGBColor(0x15, 0x80, 0x3D)
DARK_TEXT = RGBColor(0x1F, 0x29, 0x37)
LIGHT_BORDER = RGBColor(0xD1, 0xD5, 0xDB)
MISTAKE_BG = RGBColor(0xFE, 0xE2, 0xE2)
RIGHT_BG = RGBColor(0xDC, 0xFC, 0xE7)

# === FONTS ===
FONT_KO = 'Malgun Gothic'
FONT_EN = 'Arial'
FONT_HANJA = '굴림'

# === SLIDE DIMENSIONS (16:9) ===
SLIDE_WIDTH = Inches(13.333)
SLIDE_HEIGHT = Inches(7.5)

# === FONT SIZES ===
FONT_SIZE_TITLE = Pt(40)
FONT_SIZE_SUBTITLE = Pt(20)
FONT_SIZE_HEADER = Pt(28)
FONT_SIZE_BODY = Pt(20)
FONT_SIZE_SMALL = Pt(14)
FONT_SIZE_HANJA = Pt(80)
FONT_SIZE_PAGE_NUM = Pt(10)
