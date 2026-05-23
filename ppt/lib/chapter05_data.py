"""Slide data for Chapter 5: 동사의 종류 (Verb Types)."""

SLIDES = [
    {"type": "title",
     "chapter_num": 5,
     "title": "동사의 종류",
     "subtitle": "be · 일반 · 자/타 · 조 · 사역동사"},

    {"type": "agenda",
     "items": [
         "한국어 동사도 종류가 다양하다",
         "영어 동사 6가지 종류",
         "한자: 助動詞 / 使役動詞",
         "조동사·사역동사 핵심 규칙 (to 없이!)",
         "함정 동사 have의 두 얼굴"]},

    {"type": "body",
     "title": "동사 종류가 왜 이렇게 많아?",
     "content": [
         '"I can to swim well" — 외국인 친구 표정 미묘',
         "조동사 뒤에 to가 안 들어간다고?",
         "→ 동사 종류마다 *규칙*이 다름",
     ]},

    {"type": "comparison",
     "title": "한국어 동사도 종류 다양",
     "pairs": [
         ("이다 / 있다", "주체의 정체"),
         ("먹다 / 가다", "행동 (일반)"),
         ("할 수 있다", "능력 (조동사 대응)"),
         ("시키다 / 만들다", "남에게 시킴 (사역)"),
     ]},

    {"type": "body",
     "title": "영어 동사 6가지 종류",
     "content": [
         "① be동사 (am/is/are) — 이다/있다",
         "② 일반동사 (eat/run) — 행동",
         "③ 자동사 (sleep/go) — 목적어 없음",
         "④ 타동사 (eat/love) — 목적어 필요",
         "⑤ 조동사 (can/will/must) — 다른 동사 도움",
         "⑥ 사역동사 (make/let/have) — 남에게 시킴",
     ]},

    {"type": "hanja",
     "hanja": "自動詞 / 他動詞",
     "breakdown": "自(스스로) + 動 + 詞 / 他(다른) + 動 + 詞",
     "meaning": "스스로 움직임 / 남에게 영향 줌"},

    {"type": "hanja",
     "hanja": "助動詞",
     "breakdown": "助(도울 조) + 動(움직임) + 詞(말)",
     "meaning": "동사를 *돕는* 말"},

    {"type": "hanja",
     "hanja": "使役動詞",
     "breakdown": "使(부릴) + 役(부릴) + 動 + 詞",
     "meaning": "남을 *부려서 시키는* 말"},

    {"type": "body",
     "title": "발상의 관점",
     "content": [
         "옛날 사람들이 동사가 *너무 많아서*",
         "역할별 분류 시스템을 만든 거예요",
         "be(정체) / 일반(행동) / 조(돕는) / 사역(시키는)",
         "→ 각 종류마다 *문법 규칙* 따로",
     ]},

    {"type": "body",
     "title": "be동사 — 이다/있다",
     "content": [
         "I am a student. (나는 학생이다)",
         "She is at home. (그녀는 집에 있다)",
         "They are happy. (그들은 행복하다)",
         "→ 정체·존재·상태 표현",
     ]},

    {"type": "comparison",
     "title": "자동사 vs 타동사",
     "pairs": [
         ("I sleep. (목적어 없음)", "자동사"),
         ("I eat an apple. (목적어 필수)", "타동사"),
         ("She arrived. (목적어 없음)", "자동사"),
         ("She bought a book. (목적어 필수)", "타동사"),
     ]},

    {"type": "body",
     "title": "조동사 — 능력/의무/추측",
     "content": [
         "can — I can speak Korean. (능력)",
         "will — I will call you. (미래/약속)",
         "should — You should rest. (권유)",
         "must — I must finish. (강한 의무)",
     ],
     "footer": "조동사 뒤에는 항상 *동사 원형*"},

    {"type": "body",
     "title": "사역동사 — 남에게 시키기",
     "content": [
         "make — The movie made me cry.",
         "let — Let me go. (보내줘)",
         "have — I'll have her call you back.",
     ],
     "footer": "사역동사 + 목적어 + *동사 원형* 패턴"},

    {"type": "body",
     "title": "핵심 규칙 (한 줄 정리)",
     "content": [
         "조동사·사역동사 뒤에는 *to 없이* 동사 원형!",
         "I can swim (X: can to swim)",
         "Let me go (X: let me to go)",
     ]},

    {"type": "mistake",
     "number": 1,
     "wrong": "I can to swim.",
     "right": "I can swim.",
     "reason": "조동사 뒤에는 *to 없이* 동사 원형."},

    {"type": "mistake",
     "number": 2,
     "wrong": "Let me to go.",
     "right": "Let me go.",
     "reason": "사역동사(let)도 to 없이 동사 원형."},

    {"type": "mistake",
     "number": 3,
     "wrong": "He is goes to school.",
     "right": "He goes to school.  (또는 He is going)",
     "reason": "be동사 + 일반동사 동시 사용 X. 본동사는 하나만."},

    {"type": "mistake",
     "number": 4,
     "wrong": "I want.  (목적어 누락)",
     "right": "I want some coffee.",
     "reason": "want는 타동사. 목적어가 반드시 필요."},

    {"type": "comparison",
     "title": "함정: have의 두 얼굴",
     "pairs": [
         ("have + 명사 (소유)", "I have a car. (차를 가지고 있다)"),
         ("have + 사람 + 원형 (사역)", "I'll have her call you. (전화하게 시킴)"),
     ]},

    {"type": "body",
     "title": "일상 회화 — 능력 자랑",
     "content": [
         "A: Can you join us tonight?",
         "B: I might be late, but I'll come.",
         "A: We can wait. No worries.",
     ],
     "footer": "조동사 can/might/will/should — 미묘한 뉘앙스"},

    {"type": "body",
     "title": "일상 회화 — 부탁",
     "content": [
         "A: I'm so tired today.",
         "B: Let me get you a coffee.",
         "A: Could you have the kitchen make it strong?",
     ],
     "footer": "Let me / Have ~ make — 사역동사 활용"},

    {"type": "quiz_q",
     "number": 1,
     "question": "조동사 뒤에는 to + 동사 원형이 와야 한다. (O/X)",
     "options": ["O (맞음)", "X (틀림)", "조동사 종류마다 다름", "타동사일 때만 X"]},

    {"type": "quiz_a",
     "number": 1,
     "answer": "X (틀림)",
     "explanation": "조동사 뒤에는 *to 없이* 동사 원형만. 사역동사도 마찬가지."},

    {"type": "quiz_q",
     "number": 2,
     "question": "다음 단어를 영어 어순으로 배열하면?",
     "example": "me / Let / a moment / for / wait",
     "options": ["Let me wait for a moment.",
                 "Me let wait for a moment.",
                 "Let wait me for a moment.",
                 "For a moment let me wait."]},

    {"type": "quiz_a",
     "number": 2,
     "answer": "Let me wait for a moment.",
     "explanation": "사역동사 let + 목적어 me + 동사 원형 wait + 시간 부사구."},

    {"type": "quiz_q",
     "number": 3,
     "question": "'The movie made me cry'에서 made는?",
     "options": ["be동사", "자동사", "일반 타동사", "사역동사"]},

    {"type": "quiz_a",
     "number": 3,
     "answer": "사역동사",
     "explanation": "made + 목적어 me + *동사 원형* cry → 사역동사. 만약 명사가 오면 일반동사(타)."},

    {"type": "quiz_q",
     "number": 4,
     "question": "빈칸에 들어갈 조동사는?",
     "example": "I _____ speak three languages — Korean, English, and Japanese.",
     "options": ["can", "to", "for", "of"]},

    {"type": "quiz_a",
     "number": 4,
     "answer": "can",
     "explanation": "*능력*을 표현하는 대표 조동사. \"3개 언어를 할 수 있어\"."},

    {"type": "quiz_q",
     "number": 5,
     "question": "使役動詞의 '使' '役'은 모두 무슨 뜻?",
     "options": ["보내다 / 가다", "부리다 / 부리다",
                 "사용하다 / 일하다", "큰 / 강한"]},

    {"type": "quiz_a",
     "number": 5,
     "answer": "부리다 / 부리다",
     "explanation": "둘 다 \"부리다\" 의미. *시키는* 행위를 두 번 강조한 이름."},

    {"type": "body",
     "title": "정리 + 다음 장 예고",
     "content": [
         "동사 6종: be · 일반 · 자동사 · 타동사 · 조동사 · 사역동사",
         "조동사·사역동사 뒤에는 *to 없이* 동사 원형",
         "함정 동사: have, make (소유 vs 사역)",
         "다음 장: 6장 12시제 — 보스 챕터!",
     ]},
]
