"""CLI entry: generate PPT slides from chapter data files.

Usage:
    python3 generate_pptx.py 1           # 1장만
    python3 generate_pptx.py all         # 전체 7개
"""
import sys
import importlib
from pathlib import Path

# Ensure parent directory is in path so we can import ppt.lib.*
sys.path.insert(0, str(Path(__file__).parent.parent))

from ppt.lib.slide_builder import build_presentation


CHAPTER_TITLES = {
    1: ("영어 문장 구조", "01-sentence-structure"),
    2: ("to부정사", "02-to-infinitive"),
    3: ("동명사", "03-gerund"),
    4: ("분사", "04-participle"),
    5: ("동사의 종류", "05-verb-types"),
    6: ("12시제", "06-twelve-tenses"),
    7: ("8품사", "07-parts-of-speech"),
}


def generate_chapter(chapter_num):
    """Generate one chapter's .pptx file."""
    if chapter_num not in CHAPTER_TITLES:
        raise ValueError(f"Invalid chapter: {chapter_num}")

    title, filename = CHAPTER_TITLES[chapter_num]
    module_name = f"ppt.lib.chapter{chapter_num:02d}_data"

    print(f"  Loading {module_name}...")
    try:
        module = importlib.import_module(module_name)
    except ImportError as e:
        print(f"  ERROR: {module_name} not found. {e}")
        return False

    slides_data = module.SLIDES
    print(f"  Building {len(slides_data)} slides...")

    prs = build_presentation(slides_data, chapter_num=chapter_num)

    output_dir = Path(__file__).parent / 'slides'
    output_dir.mkdir(exist_ok=True)
    output_path = output_dir / f"{filename}.pptx"

    prs.save(str(output_path))
    print(f"  ✓ Saved: {output_path}")
    return True


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 generate_pptx.py [1|2|...|7|all]")
        sys.exit(1)

    arg = sys.argv[1]
    if arg == 'all':
        targets = list(CHAPTER_TITLES.keys())
    else:
        try:
            targets = [int(arg)]
        except ValueError:
            print(f"Invalid argument: {arg}")
            sys.exit(1)

    print(f"Generating {len(targets)} chapter(s)...")
    success = 0
    for ch in targets:
        print(f"\nChapter {ch}:")
        if generate_chapter(ch):
            success += 1

    print(f"\n{'='*40}")
    print(f"Done: {success}/{len(targets)} chapters generated")


if __name__ == '__main__':
    main()
