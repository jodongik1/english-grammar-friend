# 영문법 친구 — 학습 PPT

7장 영문법 교재를 PowerPoint 슬라이드로 변환한 학습 자료. 각 챕터당 1개의 .pptx 파일.

## 설치

```bash
python3 -m pip install -r requirements.txt
```

## 사용법

```bash
# 한 챕터만 생성 (예: 1장)
python3 generate_pptx.py 1

# 전체 7개 챕터 생성
python3 generate_pptx.py all
```

생성된 파일은 `slides/` 폴더에 저장됩니다.

## 파일 구조

```
ppt/
├── README.md              ← 이 파일
├── requirements.txt       ← Python 의존성
├── generate_pptx.py       ← 메인 엔트리 (CLI)
├── lib/
│   ├── theme.py           ← 색상·폰트 상수
│   ├── layouts.py         ← 7가지 슬라이드 레이아웃 함수
│   ├── slide_builder.py   ← 데이터 → 슬라이드 dispatcher
│   └── chapterNN_data.py  ← 각 챕터별 슬라이드 시퀀스 (1~7)
└── slides/                ← 생성된 .pptx 파일들
```

## 슬라이드 레이아웃 (8가지)

1. **표지** (title) — 챕터 표지
2. **목차** (agenda) — 학습 항목 5가지
3. **본문** (body) — 일반 학습 슬라이드
4. **비교표** (comparison) — 한국어 ↔ 영어 매핑
5. **한자 임팩트** (hanja) — 검은 배경 + 큰 한자
6. **흔한 실수** (mistake) — ❌ vs ✅ + 이유
7. **퀴즈 문제** (quiz_q) — 4지선다
8. **퀴즈 정답** (quiz_a) — 정답 + 해설

## 색상 팔레트

- 배경: 흰색 / 아이보리
- 강조: 부드러운 노랑 (연우색)
- 한자: 검정 + 노랑 (임팩트)
- 실수: 빨강 / 정답: 그린

## PowerPoint에서 편집

생성된 .pptx를 PowerPoint / Keynote / 한컴오피스에서 열어 편집 가능. *보기 → 슬라이드 마스터*에서 색상·폰트 일괄 변경.

## 생성된 파일 (검증 완료)

| 장 | 파일 | 슬라이드 수 |
|---|---|---|
| 1장 | 01-sentence-structure.pptx | 33 |
| 2장 | 02-to-infinitive.pptx | 29 |
| 3장 | 03-gerund.pptx | 29 |
| 4장 | 04-participle.pptx | 30 |
| 5장 | 05-verb-types.pptx | 32 |
| 6장 | 06-twelve-tenses.pptx | 34 |
| 7장 | 07-parts-of-speech.pptx | 36 |

**총 223 슬라이드**.

## 책 / 웹툰 / PPT 비교

| 형식 | 위치 | 용도 |
|---|---|---|
| **책** | `chapters/*.md` | 깊이 있는 자기 학습 |
| **웹툰** | `webtoon/` | 친근한 스토리텔링 학습 |
| **PPT** | `ppt/slides/*.pptx` | 발표·강의·자료 학습 |

세 가지 형식 모두 같은 7장 학습 내용을 *다른 방식*으로 전달합니다.
