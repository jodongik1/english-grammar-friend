# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A Korean-language English-grammar **educational content** project (book title: *용어부터 시작하는 영문법*). Not a software product — the deliverables are learning materials in three parallel formats, all covering the same 7 chapters:

| Format | Source | Output |
|---|---|---|
| Book | `chapters/NN-*.md` (Markdown) | Read directly |
| Webtoon | `webtoon/chapters/NN-*.html` + `webtoon/prompts/chNN-prompts.md` | Open `webtoon/index.html` in a browser |
| PPT | `ppt/lib/chapterNN_data.py` (slide data) + `ppt/lib/` (renderer) | `ppt/slides/NN-*.pptx` |

When changing content in one format, the other two should stay consistent (same chapter numbering, same 한자 terms, same example sentences where shared). The book is the canonical source — webtoon and PPT are derivations.

Authoring language is Korean. English appears only inside example sentences.

## Commands

The PPT generator is the only build step. Everything else is plain Markdown / HTML.

```bash
# From the ppt/ directory:
python3 -m pip install -r requirements.txt   # one-time: install python-pptx
python3 generate_pptx.py 1                   # build chapter N (1..7)
python3 generate_pptx.py all                 # build all 7 chapters
```

Output lands in `ppt/slides/*.pptx`. `generate_pptx.py` adds the repo root to `sys.path` and imports `ppt.lib.chapterNN_data`, so run it from the `ppt/` directory (not from project root).

There are no tests, no linter, no CI.

## Editorial framework (must follow when writing or editing content)

All chapters — book, webtoon script, PPT — are written under five rigid principles. Violating them is a defect, not a stylistic choice. Source: `docs/superpowers/specs/2026-05-11-elementary-english-grammar-design.md`.

1. **한국어 다리놓기** — map English grammar to a familiar Korean phrasing (e.g. `to + 동사` ≈ `~는 것`).
2. **한자 풀이** — dissect each grammar term by its Chinese characters (e.g. 부정사 = 不定詞 = 정해지지 않은 말). Every new term should get this treatment.
3. **자기발견 질문** — pose discovery questions instead of stating rules. The learner should derive the rule.
4. **일상 표현 우선** — no textbook English ("I am a boy" is banned). Use sentences a real speaker would actually say.
5. **발상의 관점** — explain *why* the structure was invented, what need it solves. The learner should understand the motivation, not just the form.

### Per-chapter 9-section template (book)

Every chapter under `chapters/` follows the same 9-section flow: 도입 → 한국어 친숙 개념 → 자기발견 질문 → 영어 매핑 → 한자 풀이 → 흔한 실수 → 한↔영 비교표 → 일상 회화 장면 → 퀴즈 5문항. Quiz answers are wrapped in `<details>` so readers attempt them first. Keep this structure when editing — don't reorder or drop sections.

### Webtoon 4-act structure

Each `webtoon/chapters/*.html` follows a 4-act story: **좌절 → 만남 → 깨달음 → 적용**. Two recurring characters: **연우** (영문법 master, 검은 단발 + 안경 + 후드티) and **이안** (영어 좌절형, 갈색 포니테일 + 카디건). Character prompt prefixes for image generation are pinned in `webtoon/README.md` — reuse them verbatim so generated images stay consistent across chapters. Cut images live at `webtoon/images/chNN/cut-NN-name.png`; missing images degrade gracefully to placeholder labels via inline `onerror`.

## PPT architecture (when editing `ppt/`)

Data-driven, not template-driven. Each chapter is a list of slide dicts; the builder dispatches by `type`.

```
generate_pptx.py            → CLI; imports ppt.lib.chapterNN_data, calls build_presentation
ppt/lib/chapterNN_data.py   → SLIDES = [{"type": "...", ...}, ...]   (the content)
ppt/lib/slide_builder.py    → BUILDERS dict maps type → layout function
ppt/lib/layouts.py          → one function per slide type (renders shapes/text)
ppt/lib/theme.py            → colors, fonts, slide dimensions (16:9, 13.333 × 7.5 in)
```

There are **8 slide types**: `title`, `agenda`, `body`, `comparison`, `hanja`, `mistake`, `quiz_q`, `quiz_a`. To add a new slide kind, add a builder function in `layouts.py` and register it in `BUILDERS` in `slide_builder.py`. Adding fields to an existing type only requires editing the relevant builder and updating the affected `chapterNN_data.py` entries.

Colors in `theme.py` are intentionally shared with the book/webtoon palette (ivory background, brand yellow, navy for English, gray for Korean, red/green for mistake/correct, dark navy + cream for 한자 impact slides). Don't introduce new colors ad hoc — extend `theme.py`.

Fonts default to `Malgun Gothic` (Korean), `Arial` (English), `굴림` (한자). These are Windows-style names; on macOS the resulting `.pptx` will fall back, which is expected — final review happens in PowerPoint/Keynote.

## Specs and plans

`docs/superpowers/specs/` holds the design docs (book, webtoon, ppt). `docs/superpowers/plans/` holds the implementation plans. Read the relevant spec before making substantive changes — they encode decisions like "5장에서 수여동사는 다루지 않는다" (intentional scope exclusions) that aren't visible from the code or chapter text alone.

## Notes for working here

- Not a git repository. Don't suggest `git` operations unless the user has initialized one.
- `.superpowers/` and `docs/superpowers/` are workflow artifacts from the superpowers skill set — don't treat them as code.
- When asked to add a new chapter or restructure existing ones, update the book, the PPT data file, and the webtoon HTML together. The README files in each subdirectory list the canonical chapter map.
