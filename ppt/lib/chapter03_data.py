"""Slide data for Chapter 3: 동명사 (Gerund)."""

SLIDES = [
    {"type": "title",
     "chapter_num": 3,
     "title": "동명사",
     "subtitle": "'~는 것'이 또 나타났다 (행위 자체)"},

    {"type": "agenda",
     "items": [
         "to부정사와 동명사 — 같은 '~는 것'?",
         "to(향함) vs -ing(진행) 프레임",
         "한자: 動名詞 (동사가 이름이 된 말)",
         "어떤 동사가 어떤 짝꿍?",
         "흔한 실수와 함정 동사 stop"]},

    {"type": "body",
     "title": "또 다른 '~는 것'의 등장",
     "content": [
         "to부정사 다음에 만난 -ing 모양의 또 다른 명사",
         "I want to sleep. (to부정사)",
         "I love sleeping. (동명사)",
         "둘 다 '자는 것'으로 번역되는데 차이가?",
     ]},

    {"type": "body",
     "title": "한국어도 미묘하게 다르다",
     "content": [
         "나는 *수영하는 것*을 원해 (앞으로 할 계획)",
         "나는 *수영하는 것* 자체를 사랑해 (취미)",
         "→ 같은 '~는 것'이지만 뉘앙스 다름",
     ],
     "footer": "한국어로는 구분 안 되지만 영어는 둘로 나눔"},

    {"type": "body",
     "title": "to vs -ing의 비밀",
     "content": [
         "*to*는 '~로, 향하다' 방향의 의미",
         "*-ing*는 '진행 중' 느낌",
         "→ to부정사 = 앞으로 향함 / 동명사 = 행위 자체",
     ]},

    {"type": "hanja",
     "hanja": "動名詞",
     "breakdown": "動(움직임) + 名(이름) + 詞(말)",
     "meaning": "동사가 이름(명사)이 된 말"},

    {"type": "body",
     "title": "발상의 관점",
     "content": [
         "옛날 사람들이 *to부정사로는 부족*했어요",
         "지금 진행 중인 활동, 취미, 습관을",
         "더 정확히 표현하고 싶었던 거죠",
         "→ -ing 모양의 두 번째 변신술 발명",
     ]},

    {"type": "body",
     "title": "to부정사를 좋아하는 동사들",
     "content": [
         "want (원하다) — I want to sleep.",
         "need (필요하다) — I need to finish.",
         "hope, plan, decide, try, promise",
         "→ 공통점: 앞으로의 행동 (방향성)",
     ]},

    {"type": "body",
     "title": "동명사를 좋아하는 동사들",
     "content": [
         "enjoy (즐기다) — I enjoy reading.",
         "finish (끝내다) — I finished doing.",
         "keep, mind, avoid, stop, practice",
         "→ 공통점: 행위 자체 / 진행 중",
     ]},

    {"type": "comparison",
     "title": "둘 다 받지만 뉘앙스 다른 동사",
     "pairs": [
         ("I like to swim. (수영하려는 선호)", "I like swimming. (수영 활동 자체)"),
         ("I love to cook. (요리해주는 상황)", "I love cooking. (요리 활동 사랑)"),
         ("I started to study. (착수)", "I started studying. (지속 중)"),
     ]},

    {"type": "mistake",
     "number": 1,
     "wrong": "I enjoy to read books.",
     "right": "I enjoy reading books.",
     "reason": "enjoy는 항상 동명사. 행위 자체가 즐거움의 대상."},

    {"type": "mistake",
     "number": 2,
     "wrong": "Do you mind to wait?",
     "right": "Do you mind waiting?",
     "reason": "mind는 항상 동명사. 정중한 부탁의 단골 표현."},

    {"type": "mistake",
     "number": 3,
     "wrong": "I want sleeping.",
     "right": "I want to sleep.",
     "reason": "want는 to부정사. '앞으로 자고 싶다'는 방향성."},

    {"type": "mistake",
     "number": 4,
     "wrong": "I'm avoiding to eat late.",
     "right": "I'm avoiding eating late.",
     "reason": "avoid는 동명사. 진행 중인 행위를 피하는 것."},

    {"type": "comparison",
     "title": "함정 동사 stop — 의미가 완전히 달라짐",
     "pairs": [
         ("stop to smoke (피우려고 멈춤)", "I stopped to smoke. (= 피움)"),
         ("stop smoking (행위 자체 멈춤)", "I stopped smoking. (= 끊음)"),
     ]},

    {"type": "mistake",
     "number": 5,
     "wrong": "My hobby is to play games. (어색)",
     "right": "My hobby is playing games.",
     "reason": "취미는 *지속되는 활동*이라 동명사가 자연스러움."},

    {"type": "body",
     "title": "일상 회화 — 취미",
     "content": [
         "A: What do you do for fun?",
         "B: I love hiking on weekends.",
         "A: Nice. I'm into cooking these days.",
     ],
     "footer": "취미는 거의 항상 동명사"},

    {"type": "body",
     "title": "일상 회화 — 정중한 부탁",
     "content": [
         "A: Do you mind closing the window?",
         "B: Sure, no problem.",
         "A: Would you mind turning off the light?",
     ],
     "footer": "mind 뒤에는 반드시 동명사"},

    {"type": "quiz_q",
     "number": 1,
     "question": "동명사는 동사를 어떤 품사로 변신시킨다?",
     "options": ["명사", "형용사", "부사", "동사"]},

    {"type": "quiz_a",
     "number": 1,
     "answer": "명사",
     "explanation": "動名詞 — 동사가 이름(명사)이 된 말. to부정사와 같은 명사 역할."},

    {"type": "quiz_q",
     "number": 2,
     "question": "다음 단어를 영어 어순으로 배열하면?",
     "example": "swimming / I / pool / in / love / the",
     "options": ["I love swimming in the pool.",
                 "I love the pool swimming in.",
                 "Swimming I love in the pool.",
                 "In the pool I love swimming."]},

    {"type": "quiz_a",
     "number": 2,
     "answer": "I love swimming in the pool.",
     "explanation": "I(주어) + love(동사) + swimming in the pool(목적어 = 동명사구)."},

    {"type": "quiz_q",
     "number": 3,
     "question": "다음 중 동명사를 받는 게 자연스러운 동사는?",
     "options": ["want", "plan", "enjoy", "hope"]},

    {"type": "quiz_a",
     "number": 3,
     "answer": "enjoy",
     "explanation": "enjoy/finish/keep/mind/avoid/stop는 모두 동명사. want/plan/hope는 to부정사."},

    {"type": "quiz_q",
     "number": 4,
     "question": "빈칸에 들어갈 형태는?",
     "example": "Do you mind _____ (open) the window?",
     "options": ["opening", "to open", "open", "opened"]},

    {"type": "quiz_a",
     "number": 4,
     "answer": "opening",
     "explanation": "mind 뒤에는 *반드시* 동명사. \"창문 좀 열어주실래요?\""},

    {"type": "quiz_q",
     "number": 5,
     "question": "動名詞의 한자 풀이로 가장 정확한 것은?",
     "options": ["움직임을 명령하는 말",
                 "동사가 이름(명사)이 된 말",
                 "동사가 명령형이 된 말",
                 "동사를 빠르게 말하는 것"]},

    {"type": "quiz_a",
     "number": 5,
     "answer": "동사가 이름(명사)이 된 말",
     "explanation": "動(움직임/동사) + 名(이름/명사) + 詞(말). 동사가 명사 역할."},

    {"type": "body",
     "title": "정리 + 다음 장 예고",
     "content": [
         "to부정사 = 앞으로 향함 / 동명사 = 행위 자체",
         "enjoy/mind/avoid는 동명사, want/plan은 to부정사",
         "함정: stop, forget, try, remember (의미 달라짐)",
         "다음 장: 4장 분사 — 같은 -ing인데 형용사 변신",
     ]},
]
