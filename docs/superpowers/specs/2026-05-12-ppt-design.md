# 영문법 친구 — 학습 PPT 디자인 문서

**작성일**: 2026-05-12
**원작**: 7장 영문법 교재 (`chapters/01-sentence-structure.md` ~ `07-parts-of-speech.md`)
**상태**: 초안 (사용자 검토 대기)

---

## 1. 프로젝트 개요

### 제목 (가제)
*영문법 친구 — 학습 PPT*

### 산출물
**7개의 .pptx 파일**, 각 챕터당 약 25~35장 슬라이드. PowerPoint / Keynote / 한컴오피스에서 자유롭게 편집 가능.

### 제작 방식
**Python-pptx 라이브러리**로 .md 파일 내용을 .pptx로 자동 생성. 변환 스크립트도 함께 제공해 *책 내용 수정 시 PPT 재생성 가능*.

### 핵심 톤
- 책의 *친근한 톤*과 *한국어 다리·한자 풀이·자기발견 질문* 원칙을 슬라이드에 그대로 반영
- 슬라이드 한 장에 *한 가지 핵심 포인트* (인지 부담 줄이기)
- 한자 풀이·흔한 실수 같은 임팩트 콘텐츠는 *별도 디자인 박스*로 강조

### 사용 시나리오
- 학습자 자기 학습용 슬라이드
- 강의/수업 자료로도 사용 가능 (선생님이 PPT 보며 설명)

### 형식 결정 사항 (브레인스토밍 결과)
| 결정 항목 | 선택 |
|---|---|
| PPT 형식 | A. 진짜 .pptx 파일 (python-pptx 생성) |
| 챕터 단위 | A. 챕터당 1개 .pptx (총 7개) |
| 슬라이드 비율 | 16:9 와이드 |
| 챕터당 슬라이드 수 | 약 25~35장 |

---

## 2. 슬라이드 구조 (각 챕터 공통 템플릿)

책의 9섹션을 슬라이드 단위로 재배치한다. 한 슬라이드 = 한 가지 핵심.

### 챕터당 슬라이드 구성

| # | 슬라이드 유형 | 내용 |
|---|---|---|
| 1 | **표지** | 챕터 번호 + 제목 + 부제 |
| 2 | **목차** | 이 챕터에서 배울 5가지 |
| 3-4 | **도입 (Hook)** | "이 용어 왜 어려운가" + 약속 |
| 5-7 | **한국어 친숙 개념** | 우리말 예시 표 + 자기발견 질문 |
| 8-9 | **자기발견 답** | 학습자가 깨닫는 순간 |
| 10-13 | **영어 매핑** | 한국어 ↔ 영어 비교, 예문 |
| 14-15 | **한자 풀이** ⭐ | 검은 배경 + 큰 한자 (임팩트 슬라이드) |
| 16-17 | **발상의 관점** | "왜 이 문법이 생겼는지" 설명 |
| 18-21 | **본문 핵심 개념** | 챕터 고유 학습 내용 |
| 22-25 | **흔한 실수** | ❌ vs ✅ 슬라이드 5~6장 |
| 26-27 | **함정 동사** | 같은 단어, 다른 의미 비교 |
| 28-29 | **일상 회화 장면** | 카페/친구/직장 시나리오 |
| 30-34 | **퀴즈** | 5문항 (Q 슬라이드 → 답 슬라이드 짝) |
| 35 | **정리 + 다음 장 예고** | 마무리 |

### 7가지 슬라이드 레이아웃 타입

1. **표지** (Title) — 큰 챕터 번호, 제목, 부제
2. **목차** (Agenda) — 번호 매긴 5개 항목
3. **본문** (Body) — 제목 + 본문 내용 (가장 흔한 형태)
4. **비교표** (Comparison) — 좌우 한국어/영어 표
5. **임팩트** (Impact / Hanja) — 한자 풀이, 핵심 통찰, 단일 큰 메시지
6. **실수** (Mistake) — ❌ 잘못 / ✅ 맞음 / 이유
7. **퀴즈** (Quiz) — 문제 슬라이드 + 정답·해설 슬라이드 짝

### 슬라이드 페이싱 (학습 리듬)

- 한 슬라이드 = 한 개념 (인지 부담 분산)
- 한자 풀이·핵심 통찰은 *임팩트 슬라이드 한 장으로* 강조
- 퀴즈는 *문제 → 정답* 두 슬라이드로 분리 (학습자가 먼저 생각하도록)

---

## 3. 비주얼 디자인

### 색상 팔레트 (책·웹툰과 일관성 유지)

```
배경 (기본):        흰색 #FFFFFF
배경 (강조):        아이보리 #FAF8F3
타이틀 (브랜드):    딥 옐로 #92400E
악센트 1 (연우):    부드러운 노랑 #F5D97A
악센트 2 (이안):    스카이 블루 #7DD3FC
한자 박스 배경:     검정 #1F2937 + 한자 #FEF3C7
영어 예문:          영어 #1E40AF / 한국어 #6B7280
실수 (❌):          빨강 #B91C1C
정답 (✅):          그린 #15803D
```

### 폰트

- **본문 한글**: 맑은 고딕 (Malgun Gothic) — 호환성 최고
- **본문 영문**: Arial — 호환성 최고
- **한자 임팩트**: 굴림체 또는 시스템 기본 한자 폰트
- **사용자가 PowerPoint에서 더 예쁜 폰트로 *일괄 변경* 가능**

### 슬라이드 비율
**16:9 와이드** (모니터·빔프로젝터 양쪽 호환)

### 7가지 레이아웃 시각 정의

**① 표지 슬라이드**
- 챕터 번호 라벨 (작게, 노랑)
- 큰 제목 (검정)
- 부제 (회색)
- 하단 "영문법 친구" 브랜딩

**② 본문 슬라이드** (가장 흔함)
- 상단 노랑 띠 (Chapter X)
- 슬라이드 제목
- 본문 (불릿 리스트 또는 단락)
- 하단 페이지 번호

**③ 한자 임팩트 슬라이드**
- 검은 배경
- 매우 큰 한자 (가운데, 노란색)
- 한자 분해 설명
- 한 줄 정의

**④ 비교표 슬라이드**
- 좌우 분할 표 (한국어 / 영어)
- 4-6개 매핑 항목

**⑤ 실수 슬라이드**
- ❌ Wrong 예문 (빨강)
- ✅ Right 예문 (그린)
- 💡 이유 한 줄

**⑥ 퀴즈 문제 슬라이드**
- "QUIZ N" 헤더
- 문제 + 예문
- 4지선다 옵션 (a, b, c, d)

**⑦ 퀴즈 정답 슬라이드**
- "QUIZ N — 정답" 헤더
- 정답 (그린, 큰 글씨)
- 해설 (작게, 회색)

---

## 4. 기술 구현

### 의존성
```bash
pip install python-pptx
```

순수 Python으로 PowerPoint 파일 생성. PowerPoint 설치 불필요. 모든 OS 호환.

### 파이프라인

```
chapters/01-sentence-structure.md
       ↓ (수동 정의)
  ppt/lib/chapter01_data.py (슬라이드 시퀀스)
       ↓ (변환)
  ppt/lib/slide_builder.py (레이아웃 적용)
       ↓ (생성)
ppt/slides/01-sentence-structure.pptx
```

### 모듈 구조

```
ppt/
├── README.md                       ← PPT 사용법 + 디자인 가이드
├── generate_pptx.py                ← 메인 엔트리 (CLI)
├── lib/
│   ├── __init__.py
│   ├── theme.py                    ← 색상·폰트 상수
│   ├── layouts.py                  ← 7가지 슬라이드 레이아웃 함수
│   ├── slide_builder.py            ← 데이터 → 슬라이드 생성
│   ├── chapter01_data.py           ← 1장 슬라이드 시퀀스 정의
│   ├── chapter02_data.py
│   ├── ... (각 챕터별)
│   └── chapter07_data.py
└── slides/                         ← 생성된 .pptx (7개)
```

### 데이터 구조 예시

각 챕터의 슬라이드 시퀀스를 Python 리스트로 정의:

```python
# ppt/lib/chapter01_data.py
SLIDES = [
    {"type": "title",
     "title": "영어 문장 구조",
     "subtitle": "1~5형식, 자리가 곧 의미",
     "chapter_num": 1},

    {"type": "agenda",
     "items": ["한국어는 어순 자유", "영어는 자리가 곧 의미",
               "5형식 한눈에", "흔한 실수 5가지", "퀴즈 5문항"]},

    {"type": "body",
     "title": "한국어는 단어를 어디 놓아도 통한다",
     "content": ["철수가 사과를 먹는다",
                 "사과를 철수가 먹는다",
                 "먹는다 철수가 사과를"],
     "footer": "비밀: 조사가 역할 표시"},

    {"type": "hanja",
     "hanja": "主語 / 動詞",
     "breakdown": "主(주인) + 語(말) / 動(움직임) + 詞(말)",
     "meaning": "주인이 되는 말 / 움직임 나타내는 말"},

    {"type": "mistake",
     "wrong": "Apple eats me.",
     "right": "I eat an apple.",
     "reason": "자리 바꾸면 의미 뒤집힘"},

    {"type": "quiz_q",
     "number": 1,
     "question": "다음 문장은 몇 형식?",
     "example": "She became a doctor.",
     "options": ["1형식", "2형식", "3형식", "5형식"]},

    {"type": "quiz_a",
     "number": 1,
     "answer": "2형식",
     "explanation": "became 뒤에 주어 상태 보충 → S+V+C"},
]
```

### 7가지 레이아웃 빌더 함수

`ppt/lib/layouts.py`에 각 타입별 함수:

```python
def build_title_slide(prs, data): ...
def build_agenda_slide(prs, data): ...
def build_body_slide(prs, data): ...
def build_comparison_slide(prs, data): ...
def build_hanja_slide(prs, data): ...
def build_mistake_slide(prs, data): ...
def build_quiz_q_slide(prs, data): ...
def build_quiz_a_slide(prs, data): ...
```

`slide_builder.py`가 `data["type"]`에 따라 적절한 함수를 dispatch.

### CLI 사용법

```bash
# 한 챕터만 생성
python ppt/generate_pptx.py 01

# 전체 7개 생성
python ppt/generate_pptx.py all

# 결과: ppt/slides/01-sentence-structure.pptx 등
```

### 진행 순서

1. **인프라**: `ppt/` 디렉토리 + theme.py + layouts.py + slide_builder.py
2. **1장 데이터** + **1장 .pptx 생성** (프로토타입 검증)
3. 검증 후 2~7장 데이터 파일 작성 + .pptx 생성
4. README + 최종 통합 검토

---

## 5. 파일 구조 (전체 프로젝트 관점)

```
point-english-grammar/
├── chapters/                       ← 원본 책 (변경 없음)
├── webtoon/                        ← 웹툰 (변경 없음)
└── ppt/                            ← 신규
    ├── README.md
    ├── generate_pptx.py
    ├── lib/
    │   ├── theme.py
    │   ├── layouts.py
    │   ├── slide_builder.py
    │   └── chapterNN_data.py × 7
    └── slides/
        └── NN-name.pptx × 7
```

---

## 6. 다음 단계

1. 이 디자인 문서를 사용자가 검토
2. 승인되면 구현 계획(writing-plans 스킬) 작성
3. **1장(영어 문장 구조) 프로토타입**부터 순차적으로 구현
4. 검증 후 2~7장 확장
