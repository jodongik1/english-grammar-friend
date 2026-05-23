"""Seven slide layout builders for English Grammar Friend PPT.

Each builder takes a pptx.Presentation object and a data dict,
and adds one slide to the presentation.
"""
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

from ppt.lib.theme import (
    WHITE, IVORY, BRAND_YELLOW, ACCENT_YEONWOO, ACCENT_IAN,
    HANJA_BG, HANJA_FG, ENGLISH_NAVY, KOREAN_GRAY,
    MISTAKE_RED, RIGHT_GREEN, DARK_TEXT, LIGHT_BORDER,
    MISTAKE_BG, RIGHT_BG,
    FONT_KO, FONT_EN, FONT_HANJA,
    SLIDE_WIDTH, SLIDE_HEIGHT,
    FONT_SIZE_TITLE, FONT_SIZE_SUBTITLE, FONT_SIZE_HEADER,
    FONT_SIZE_BODY, FONT_SIZE_SMALL, FONT_SIZE_HANJA, FONT_SIZE_PAGE_NUM,
)


def _add_blank_slide(prs):
    """Add a blank slide using the blank layout (no placeholders)."""
    blank_layout = prs.slide_layouts[6]
    return prs.slides.add_slide(blank_layout)


def _set_background(slide, color):
    """Set the slide background to a solid color."""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color


def _add_text_box(slide, left, top, width, height, text,
                  font_name=FONT_KO, font_size=FONT_SIZE_BODY,
                  color=DARK_TEXT, bold=False, align=PP_ALIGN.LEFT,
                  anchor=MSO_ANCHOR.TOP):
    """Add a text box. Returns the text frame for further styling."""
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    p = tf.paragraphs[0]
    p.alignment = align
    p.text = text
    run = p.runs[0]
    run.font.name = font_name
    run.font.size = font_size
    run.font.color.rgb = color
    run.font.bold = bold
    return tf


def _add_rectangle(slide, left, top, width, height,
                   fill_color, line_color=None, line_width=Pt(0)):
    """Add a filled rectangle."""
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                   left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if line_color is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line_color
        shape.line.width = line_width
    shape.shadow.inherit = False
    return shape


# === 1. 표지 슬라이드 ===
def build_title_slide(prs, data):
    """Chapter cover slide.

    data: {chapter_num: int, title: str, subtitle: str}
    """
    slide = _add_blank_slide(prs)
    _set_background(slide, WHITE)

    _add_text_box(slide,
                  Inches(0.7), Inches(2.5), Inches(12), Inches(0.5),
                  text=f"CHAPTER {data['chapter_num']}",
                  font_name=FONT_EN, font_size=Pt(20),
                  color=BRAND_YELLOW, bold=True, align=PP_ALIGN.CENTER)

    _add_text_box(slide,
                  Inches(0.7), Inches(3.2), Inches(12), Inches(1.5),
                  text=data['title'],
                  font_name=FONT_KO, font_size=Pt(60),
                  color=DARK_TEXT, bold=True, align=PP_ALIGN.CENTER)

    _add_text_box(slide,
                  Inches(0.7), Inches(4.7), Inches(12), Inches(0.8),
                  text=data['subtitle'],
                  font_name=FONT_KO, font_size=Pt(24),
                  color=KOREAN_GRAY, align=PP_ALIGN.CENTER)

    _add_text_box(slide,
                  Inches(0.7), Inches(6.8), Inches(12), Inches(0.4),
                  text="─── 영문법 친구 ───",
                  font_name=FONT_KO, font_size=Pt(12),
                  color=KOREAN_GRAY, align=PP_ALIGN.CENTER)

    return slide


# === 2. 목차 슬라이드 ===
def build_agenda_slide(prs, data):
    """Agenda / Table of contents.

    data: {items: List[str]}
    """
    slide = _add_blank_slide(prs)
    _set_background(slide, WHITE)

    _add_rectangle(slide, Inches(0), Inches(0),
                   SLIDE_WIDTH, Inches(0.4),
                   fill_color=ACCENT_YEONWOO)

    _add_text_box(slide,
                  Inches(0.7), Inches(0.8), Inches(12), Inches(0.8),
                  text="오늘 배울 것",
                  font_name=FONT_KO, font_size=FONT_SIZE_HEADER,
                  color=DARK_TEXT, bold=True)

    for i, item in enumerate(data['items']):
        y = Inches(2.0 + i * 0.85)
        _add_text_box(slide,
                      Inches(1.0), y, Inches(0.7), Inches(0.7),
                      text=f"{i+1}.",
                      font_name=FONT_EN, font_size=Pt(28),
                      color=BRAND_YELLOW, bold=True)
        _add_text_box(slide,
                      Inches(2.0), y, Inches(10), Inches(0.7),
                      text=item,
                      font_name=FONT_KO, font_size=Pt(24),
                      color=DARK_TEXT, anchor=MSO_ANCHOR.MIDDLE)

    return slide


# === 3. 본문 슬라이드 ===
def build_body_slide(prs, data):
    """Body content slide (most common).

    data: {title: str, content: List[str], footer: str (optional),
           chapter_num: int}
    """
    slide = _add_blank_slide(prs)
    _set_background(slide, WHITE)

    _add_rectangle(slide, Inches(0), Inches(0),
                   SLIDE_WIDTH, Inches(0.4),
                   fill_color=ACCENT_YEONWOO)

    chapter_label = f"Chapter {data.get('chapter_num', '')}"
    _add_text_box(slide,
                  Inches(0.5), Inches(0.05), Inches(6), Inches(0.3),
                  text=chapter_label,
                  font_name=FONT_EN, font_size=Pt(12),
                  color=BRAND_YELLOW, bold=True)

    _add_text_box(slide,
                  Inches(0.7), Inches(0.7), Inches(12), Inches(1.0),
                  text=data['title'],
                  font_name=FONT_KO, font_size=FONT_SIZE_HEADER,
                  color=DARK_TEXT, bold=True)

    _add_rectangle(slide, Inches(0.7), Inches(1.8),
                   Inches(2.5), Pt(2),
                   fill_color=ACCENT_YEONWOO)

    for i, line in enumerate(data['content']):
        y = Inches(2.2 + i * 0.65)
        bullet_text = f"•  {line}"
        _add_text_box(slide,
                      Inches(1.0), y, Inches(11), Inches(0.6),
                      text=bullet_text,
                      font_name=FONT_KO, font_size=FONT_SIZE_BODY,
                      color=DARK_TEXT)

    if data.get('footer'):
        _add_text_box(slide,
                      Inches(0.7), Inches(6.4), Inches(12), Inches(0.5),
                      text=f"→ {data['footer']}",
                      font_name=FONT_KO, font_size=Pt(18),
                      color=BRAND_YELLOW, bold=True)

    return slide


# === 4. 비교표 슬라이드 ===
def build_comparison_slide(prs, data):
    """Korean-English comparison table.

    data: {title: str, pairs: List[Tuple[str, str]], chapter_num: int}
    """
    slide = _add_blank_slide(prs)
    _set_background(slide, WHITE)

    _add_rectangle(slide, Inches(0), Inches(0),
                   SLIDE_WIDTH, Inches(0.4),
                   fill_color=ACCENT_YEONWOO)

    _add_text_box(slide,
                  Inches(0.7), Inches(0.7), Inches(12), Inches(1.0),
                  text=data['title'],
                  font_name=FONT_KO, font_size=FONT_SIZE_HEADER,
                  color=DARK_TEXT, bold=True)

    # Column headers
    _add_rectangle(slide, Inches(1.0), Inches(2.0),
                   Inches(5.5), Inches(0.6),
                   fill_color=ACCENT_YEONWOO)
    _add_text_box(slide,
                  Inches(1.0), Inches(2.0), Inches(5.5), Inches(0.6),
                  text="한국어",
                  font_name=FONT_KO, font_size=Pt(18),
                  color=DARK_TEXT, bold=True, align=PP_ALIGN.CENTER,
                  anchor=MSO_ANCHOR.MIDDLE)

    _add_rectangle(slide, Inches(6.8), Inches(2.0),
                   Inches(5.5), Inches(0.6),
                   fill_color=ACCENT_IAN)
    _add_text_box(slide,
                  Inches(6.8), Inches(2.0), Inches(5.5), Inches(0.6),
                  text="English",
                  font_name=FONT_EN, font_size=Pt(18),
                  color=DARK_TEXT, bold=True, align=PP_ALIGN.CENTER,
                  anchor=MSO_ANCHOR.MIDDLE)

    # Rows
    for i, (ko, en) in enumerate(data['pairs']):
        y = Inches(2.7 + i * 0.65)
        _add_rectangle(slide, Inches(1.0), y,
                       Inches(5.5), Inches(0.55),
                       fill_color=WHITE,
                       line_color=LIGHT_BORDER, line_width=Pt(1))
        _add_text_box(slide,
                      Inches(1.0), y, Inches(5.5), Inches(0.55),
                      text=ko,
                      font_name=FONT_KO, font_size=Pt(16),
                      color=DARK_TEXT, align=PP_ALIGN.CENTER,
                      anchor=MSO_ANCHOR.MIDDLE)
        _add_rectangle(slide, Inches(6.8), y,
                       Inches(5.5), Inches(0.55),
                       fill_color=WHITE,
                       line_color=LIGHT_BORDER, line_width=Pt(1))
        _add_text_box(slide,
                      Inches(6.8), y, Inches(5.5), Inches(0.55),
                      text=en,
                      font_name=FONT_EN, font_size=Pt(16),
                      color=ENGLISH_NAVY, align=PP_ALIGN.CENTER,
                      anchor=MSO_ANCHOR.MIDDLE)

    return slide


# === 5. 한자 임팩트 슬라이드 ===
def build_hanja_slide(prs, data):
    """Hanja impact slide (black background, big Chinese characters).

    data: {hanja: str, breakdown: str, meaning: str}
    """
    slide = _add_blank_slide(prs)
    _set_background(slide, HANJA_BG)

    _add_text_box(slide,
                  Inches(0.7), Inches(1.5), Inches(12), Inches(2.5),
                  text=data['hanja'],
                  font_name=FONT_HANJA, font_size=FONT_SIZE_HANJA,
                  color=HANJA_FG, bold=True, align=PP_ALIGN.CENTER,
                  anchor=MSO_ANCHOR.MIDDLE)

    _add_text_box(slide,
                  Inches(0.7), Inches(4.5), Inches(12), Inches(1.0),
                  text=data['breakdown'],
                  font_name=FONT_KO, font_size=Pt(22),
                  color=HANJA_FG, align=PP_ALIGN.CENTER)

    _add_text_box(slide,
                  Inches(0.7), Inches(5.8), Inches(12), Inches(1.0),
                  text=f"= {data['meaning']}",
                  font_name=FONT_KO, font_size=Pt(28),
                  color=HANJA_FG, bold=True, align=PP_ALIGN.CENTER)

    return slide


# === 6. 흔한 실수 슬라이드 ===
def build_mistake_slide(prs, data):
    """Common mistake slide (wrong vs right).

    data: {number: int (optional), wrong: str, right: str, reason: str,
           chapter_num: int}
    """
    slide = _add_blank_slide(prs)
    _set_background(slide, WHITE)

    _add_rectangle(slide, Inches(0), Inches(0),
                   SLIDE_WIDTH, Inches(0.4),
                   fill_color=ACCENT_YEONWOO)

    title = "흔한 실수"
    if data.get('number'):
        title += f" #{data['number']}"
    _add_text_box(slide,
                  Inches(0.7), Inches(0.7), Inches(12), Inches(1.0),
                  text=title,
                  font_name=FONT_KO, font_size=FONT_SIZE_HEADER,
                  color=DARK_TEXT, bold=True)

    # Wrong row
    _add_rectangle(slide, Inches(1.0), Inches(2.2),
                   Inches(11.3), Inches(1.0),
                   fill_color=MISTAKE_BG)
    _add_text_box(slide,
                  Inches(1.3), Inches(2.2), Inches(11), Inches(1.0),
                  text=f"❌  {data['wrong']}",
                  font_name=FONT_EN, font_size=Pt(22),
                  color=MISTAKE_RED, bold=True,
                  anchor=MSO_ANCHOR.MIDDLE)

    # Arrow
    _add_text_box(slide,
                  Inches(6.0), Inches(3.3), Inches(1), Inches(0.5),
                  text="↓",
                  font_name=FONT_EN, font_size=Pt(28),
                  color=KOREAN_GRAY, align=PP_ALIGN.CENTER)

    # Right row
    _add_rectangle(slide, Inches(1.0), Inches(3.9),
                   Inches(11.3), Inches(1.0),
                   fill_color=RIGHT_BG)
    _add_text_box(slide,
                  Inches(1.3), Inches(3.9), Inches(11), Inches(1.0),
                  text=f"✅  {data['right']}",
                  font_name=FONT_EN, font_size=Pt(22),
                  color=RIGHT_GREEN, bold=True,
                  anchor=MSO_ANCHOR.MIDDLE)

    # Reason
    _add_text_box(slide,
                  Inches(1.0), Inches(5.4), Inches(11.3), Inches(1.5),
                  text=f"💡 {data['reason']}",
                  font_name=FONT_KO, font_size=Pt(18),
                  color=DARK_TEXT, anchor=MSO_ANCHOR.MIDDLE)

    return slide


# === 7. 퀴즈 문제 슬라이드 ===
def build_quiz_q_slide(prs, data):
    """Quiz question slide.

    data: {number: int, question: str, example: str (optional),
           options: List[str]}
    """
    slide = _add_blank_slide(prs)
    _set_background(slide, IVORY)

    _add_text_box(slide,
                  Inches(0.7), Inches(0.5), Inches(12), Inches(0.8),
                  text=f"QUIZ {data['number']}",
                  font_name=FONT_EN, font_size=Pt(32),
                  color=BRAND_YELLOW, bold=True)

    _add_text_box(slide,
                  Inches(0.7), Inches(1.6), Inches(12), Inches(1.0),
                  text=data['question'],
                  font_name=FONT_KO, font_size=Pt(22),
                  color=DARK_TEXT, bold=True)

    # Optional example sentence
    options_y_start = 3.0
    if data.get('example'):
        _add_rectangle(slide, Inches(1.0), Inches(2.8),
                       Inches(11.3), Inches(0.9),
                       fill_color=WHITE,
                       line_color=ACCENT_YEONWOO, line_width=Pt(2))
        _add_text_box(slide,
                      Inches(1.0), Inches(2.8), Inches(11.3), Inches(0.9),
                      text=f'"{data["example"]}"',
                      font_name=FONT_EN, font_size=Pt(20),
                      color=ENGLISH_NAVY, align=PP_ALIGN.CENTER,
                      anchor=MSO_ANCHOR.MIDDLE)
        options_y_start = 4.1

    # Options (a, b, c, d) in 2 columns
    letters = ['a', 'b', 'c', 'd']
    for i, option in enumerate(data['options']):
        row = i // 2
        col = i % 2
        x = Inches(1.0 + col * 6.0)
        y = Inches(options_y_start + row * 0.9)
        _add_text_box(slide,
                      x, y, Inches(5.5), Inches(0.7),
                      text=f"{letters[i]})  {option}",
                      font_name=FONT_KO, font_size=Pt(18),
                      color=DARK_TEXT, anchor=MSO_ANCHOR.MIDDLE)

    return slide


# === 8. 퀴즈 정답 슬라이드 ===
def build_quiz_a_slide(prs, data):
    """Quiz answer slide.

    data: {number: int, answer: str, explanation: str}
    """
    slide = _add_blank_slide(prs)
    _set_background(slide, IVORY)

    _add_text_box(slide,
                  Inches(0.7), Inches(0.5), Inches(12), Inches(0.8),
                  text=f"QUIZ {data['number']} — 정답",
                  font_name=FONT_KO, font_size=Pt(32),
                  color=BRAND_YELLOW, bold=True)

    _add_text_box(slide,
                  Inches(0.7), Inches(2.0), Inches(12), Inches(1.5),
                  text=f"정답: {data['answer']}",
                  font_name=FONT_KO, font_size=Pt(40),
                  color=RIGHT_GREEN, bold=True, align=PP_ALIGN.CENTER)

    _add_rectangle(slide, Inches(1.0), Inches(4.0),
                   Inches(11.3), Pt(2),
                   fill_color=LIGHT_BORDER)

    _add_text_box(slide,
                  Inches(1.0), Inches(4.4), Inches(11.3), Inches(2.5),
                  text=data['explanation'],
                  font_name=FONT_KO, font_size=Pt(18),
                  color=DARK_TEXT, align=PP_ALIGN.CENTER,
                  anchor=MSO_ANCHOR.TOP)

    return slide
