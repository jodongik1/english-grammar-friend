# 영문법 친구 — 웹툰

7장 영문법 교재를 한국 웹툰 스타일로 변환한 프로젝트. 영문법 마스터 친구(연우)가 영어 좌절한 친구(이안)에게 친구처럼 설명해주는 4막 스토리.

## 캐릭터 시트

### 연우 (영문법 마스터)
- 22세 여학생, 대학생 (영문과 4학년)
- 검은 단발 + 둥근 금속 안경 + 후드티
- AI 프롬프트 prefix:
  ```
  Yeonwoo, 22yo Korean female university student, shoulder-length black bob hair,
  round metal-frame glasses, hoodie, gentle smile, Korean webtoon style, soft shading
  ```

### 이안 (영어 좌절형)
- 22세 여학생, 대학생 (공대생)
- 갈색 긴 머리 (포니테일) + 안경 없음 + 카디건
- AI 프롬프트 prefix:
  ```
  Ian, 22yo Korean female university student, long brown hair often in ponytail,
  no glasses, big expressive eyes, casual cardigan, Korean webtoon style, soft shading
  ```

## 사용 방법

1. `index.html`을 브라우저로 열어 목차에서 챕터 선택
2. 챕터 페이지에서 각 컷이 placeholder 이미지로 표시됨
3. `prompts/chNN-prompts.md`에서 각 컷의 AI 프롬프트를 복사
4. AI 이미지 도구(DALL-E 3 / Midjourney V6 / Gemini Image 등)에서 실행
5. 생성된 이미지를 `images/chNN/cut-NN-name.png` 형식으로 저장
6. 브라우저 새로고침 → 이미지가 자동으로 표시됨

## 추천 AI 도구

| 도구 | 장점 | 단점 |
|---|---|---|
| **DALL-E 3** (ChatGPT Plus) | 한국 캐릭터 자연스러움, 텍스트 처리 좋음 | 월 $20 |
| **Midjourney V6** | 웹툰 스타일 표현력 강함 | 별도 Discord 가입 |
| **Gemini Image** (구글) | 무료, 빠름 | 품질 변동 있음 |
| **Stable Diffusion** (로컬) | 무료, 무제한 | 설치 필요, GPU 권장 |

## 챕터 목차

1. [영어 문장 구조](chapters/01-sentence-structure.html)
2. [to부정사](chapters/02-to-infinitive.html)
3. [동명사](chapters/03-gerund.html)
4. [분사](chapters/04-participle.html)
5. [동사의 종류](chapters/05-verb-types.html)
6. [12시제](chapters/06-twelve-tenses.html)
7. [8품사 (정리편)](chapters/07-parts-of-speech.html)

## 진행 순서

1. 인프라 셋업
2. **2장 to부정사 (프로토타입)** — 형식·페이싱·AI 프롬프트 검증
3. 검증 후 나머지 6개 챕터 동일 패턴
4. 인덱스 + 챕터간 네비게이션 마무리

## 파일 구조

```
webtoon/
├── README.md                          ← 이 파일
├── index.html                         ← 메인 진입 (목차)
├── style.css                          ← 모든 챕터 공유 스타일
├── _template.html                     ← 챕터 작성 시 복사용 베이스
├── chapters/                          ← 챕터별 HTML
│   └── NN-name.html
├── images/                            ← AI 생성 이미지 (사용자가 채움)
│   └── chNN/
│       └── cut-NN-name.png
└── prompts/                           ← 컷별 AI 이미지 프롬프트
    └── chNN-prompts.md
```
