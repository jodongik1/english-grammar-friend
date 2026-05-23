"""Dispatcher that builds slides from slide data dicts."""
from pptx import Presentation

from ppt.lib.theme import SLIDE_WIDTH, SLIDE_HEIGHT
from ppt.lib.layouts import (
    build_title_slide,
    build_agenda_slide,
    build_body_slide,
    build_comparison_slide,
    build_hanja_slide,
    build_mistake_slide,
    build_quiz_q_slide,
    build_quiz_a_slide,
)


BUILDERS = {
    'title': build_title_slide,
    'agenda': build_agenda_slide,
    'body': build_body_slide,
    'comparison': build_comparison_slide,
    'hanja': build_hanja_slide,
    'mistake': build_mistake_slide,
    'quiz_q': build_quiz_q_slide,
    'quiz_a': build_quiz_a_slide,
}


def build_presentation(slides_data, chapter_num=None):
    """Build a Presentation from a list of slide data dicts."""
    prs = Presentation()
    prs.slide_width = SLIDE_WIDTH
    prs.slide_height = SLIDE_HEIGHT

    for slide_data in slides_data:
        slide_type = slide_data['type']
        if slide_type not in BUILDERS:
            raise ValueError(f"Unknown slide type: {slide_type}")
        if chapter_num is not None and 'chapter_num' not in slide_data:
            slide_data = {**slide_data, 'chapter_num': chapter_num}
        builder = BUILDERS[slide_type]
        builder(prs, slide_data)

    return prs
