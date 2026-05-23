"""Slide data for Chapter 4: 분사 (Participle)."""

SLIDES = [
    {"type": "title",
     "chapter_num": 4,
     "title": "분사",
     "subtitle": "동사를 형용사로 변신시키는 마법 (현재/과거)"},

    {"type": "agenda",
     "items": [
         "한국어의 '~는 / ~된' 어미",
         "영어 -ing(현재분사) vs -ed(과거분사)",
         "한자: 分詞 (나누어 쓰는 말)",
         "능동/수동: 감정 형용사 최대 실수",
         "퀴즈 5문항"]},

    {"type": "body",
     "title": "또 등장한 -ing의 정체",
     "content": [
         "the walking man (걷고 있는 사람)",
         "a broken window (부서진 창문)",
         "→ 동사가 *형용사*처럼 명사를 꾸민다",
     ],
     "footer": "이게 바로 *분사*"},

    {"type": "comparison",
     "title": "한국어도 두 어미로 변신",
     "pairs": [
         ("걷는 사람 (지금)", "걸은 사람 (이미)"),
         ("부수는 사람", "부서진 창문"),
         ("쓰는 글", "쓴 글"),
         ("굽는 닭", "구운 닭"),
     ]},

    {"type": "body",
     "title": "영어도 두 가지 형태",
     "content": [
         "한국어 '~는' = 영어 *-ing* (현재분사)",
         "한국어 '~된' = 영어 *-ed/불규칙* (과거분사)",
         "→ 두 가지 변신술",
     ]},

    {"type": "hanja",
     "hanja": "分詞",
     "breakdown": "分(나눌) + 詞(말)",
     "meaning": "나누어 쓰는 말 (현재/과거)"},

    {"type": "body",
     "title": "발상의 관점",
     "content": [
         "옛날 사람들이 *명사*를 꾸미고 싶을 때,",
         "그 명사가 *동작 중인지* (-ing)",
         "*동작이 일어난 상태인지* (-ed)를 표시",
         "→ 동사 → 형용사 변신술 발명",
     ]},

    {"type": "body",
     "title": "현재분사 (-ing) — 진행/능동",
     "content": [
         "동작을 *스스로* 하고 있는 = 능동",
         "a sleeping baby (자고 있는 아기)",
         "a walking man (걷고 있는 사람)",
         "boiling water (끓는 물)",
     ]},

    {"type": "body",
     "title": "과거분사 (-ed) — 완료/수동",
     "content": [
         "동작이 일어나서 *상태가 된* = 수동",
         "a broken window (부서진 창문)",
         "a boiled egg (삶은 계란)",
         "a stolen bike (도둑맞은 자전거)",
     ]},

    {"type": "body",
     "title": "감정 형용사 — 최대 실수 포인트",
     "content": [
         "*-ing* = 감정을 *주는* 쪽",
         "*-ed* = 감정을 *느끼는* 쪽",
         "boring movie / bored viewer",
         "→ 영화가 지루함을 *주고*, 시청자가 *느낌*",
     ]},

    {"type": "comparison",
     "title": "감정 형용사 짝꿍",
     "pairs": [
         ("boring (지루하게 만드는)", "bored (지루함을 느끼는)"),
         ("interesting (흥미를 주는)", "interested (흥미를 느끼는)"),
         ("exciting (흥분시키는)", "excited (흥분한)"),
         ("tiring (피곤하게 하는)", "tired (피곤한)"),
     ]},

    {"type": "mistake",
     "number": 1,
     "wrong": "I'm so boring today.",
     "right": "I'm so bored today.",
     "reason": "내가 '재미없는 사람'이 되어버림. 감정 -ing/-ed 헷갈리기 최대 실수."},

    {"type": "mistake",
     "number": 2,
     "wrong": "The movie was excited.",
     "right": "The movie was exciting.",
     "reason": "영화가 흥분을 *주는* 쪽이므로 -ing."},

    {"type": "mistake",
     "number": 3,
     "wrong": "I have broked my phone.",
     "right": "I have broken my phone.",
     "reason": "break의 과거분사는 *broken* (불규칙). 자주 쓰는 거 외워두기."},

    {"type": "mistake",
     "number": 4,
     "wrong": "a girl beautiful",
     "right": "a beautiful girl",
     "reason": "분사·형용사 한 단어로 꾸미면 *명사 앞*."},

    {"type": "comparison",
     "title": "동명사 vs 현재분사 (같은 -ing!)",
     "pairs": [
         ("Walking is good. (동명사 = 명사 자리)", "the walking man (현재분사 = 형용사)"),
         ("I like cooking. (동명사 = 목적어)", "the cooking mom (현재분사 = 명사 꾸밈)"),
     ]},

    {"type": "body",
     "title": "자주 쓰는 불규칙 과거분사",
     "content": [
         "break → broke → *broken*",
         "eat → ate → *eaten*",
         "write → wrote → *written*",
         "do → did → *done* / go → went → *gone*",
     ],
     "footer": "자주 쓰는 20개 정도면 시제(6장)도 수월"},

    {"type": "body",
     "title": "일상 회화 — 사람 묘사",
     "content": [
         "A: Who is that?",
         "B: The man sitting by the window?",
         "A: The one wearing glasses?",
         "B: Yeah, that's my coworker.",
     ],
     "footer": "사람 가리킬 때 현재분사 자주 사용"},

    {"type": "body",
     "title": "일상 회화 — 메뉴",
     "content": [
         "A: What are you having?",
         "B: I'll get the grilled chicken.",
         "A: I want fried rice.",
         "B: The steamed vegetables look good.",
     ],
     "footer": "음식 조리법은 거의 과거분사"},

    {"type": "quiz_q",
     "number": 1,
     "question": "분사는 동사를 어떤 품사로 변신시킨다?",
     "options": ["명사", "형용사", "부사", "감탄사"]},

    {"type": "quiz_a",
     "number": 1,
     "answer": "형용사",
     "explanation": "분사 = 동사를 형용사로 변신. 명사 변신은 to부정사/동명사."},

    {"type": "quiz_q",
     "number": 2,
     "question": "다음 단어를 영어 어순으로 배열하면?",
     "example": "baby / sleeping / cute / is / so / the",
     "options": ["The sleeping baby is so cute.",
                 "Sleeping the baby is so cute.",
                 "The baby sleeping is so cute.",
                 "Is the sleeping baby so cute."]},

    {"type": "quiz_a",
     "number": 2,
     "answer": "The sleeping baby is so cute.",
     "explanation": "한 단어 분사(sleeping)는 명사(baby) 앞. 2형식 (S+V+C)."},

    {"type": "quiz_q",
     "number": 3,
     "question": "다음 중 올바른 짝은?",
     "options": ["movie boring / I bored",
                 "movie boring / I boring",
                 "movie bored / I bored",
                 "movie bored / I boring"]},

    {"type": "quiz_a",
     "number": 3,
     "answer": "movie boring / I bored",
     "explanation": "영화는 지루함을 *주는* (boring), 나는 *느끼는* (bored)."},

    {"type": "quiz_q",
     "number": 4,
     "question": "빈칸에 들어갈 분사 형태는?",
     "example": "Look at that guy _____ (read) a book.",
     "options": ["reading", "read", "reads", "to read"]},

    {"type": "quiz_a",
     "number": 4,
     "answer": "reading",
     "explanation": "현재분사 reading이 명사 guy를 뒤에서 꾸밈. \"책 읽고 있는 그 남자\"."},

    {"type": "quiz_q",
     "number": 5,
     "question": "分詞의 한자 '分'은 무슨 뜻?",
     "options": ["합치다", "나누다", "작다", "강하다"]},

    {"type": "quiz_a",
     "number": 5,
     "answer": "나누다",
     "explanation": "分(나눌) + 詞(말) = 나누어 쓰는 말. 현재/과거 두 갈래."},

    {"type": "body",
     "title": "정리 + 다음 장 예고",
     "content": [
         "분사 = 동사를 *형용사*로 변신",
         "현재분사 (-ing) = 진행/능동 / 과거분사 (-ed) = 완료/수동",
         "감정 -ing(주는 쪽) / -ed(느끼는 쪽) 최대 실수",
         "다음 장: 5장 동사의 종류 — be·일반·조·사역",
     ]},
]
