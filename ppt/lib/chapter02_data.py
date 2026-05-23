"""Slide data for Chapter 2: to부정사 (to-infinitive)."""

SLIDES = [
    {"type": "title",
     "chapter_num": 2,
     "title": "to부정사",
     "subtitle": "동사를 명사로 변신시키는 마법 (\"~는 것\")"},

    {"type": "agenda",
     "items": [
         "우리말 '~는 것'에서 시작",
         "to + 동사 = '~는 것'",
         "한자: 不定詞 (정해지지 않은 말)",
         "흔한 실수와 함정 동사",
         "퀴즈 5문항"]},

    {"type": "body",
     "title": "이 용어 왜 어려운가",
     "content": [
         "영어공부를 포기하게 만드는 용어 1순위",
         "근데 사실 이름만 무서운 거였어요",
         "한 줄 정리: \"to부정사 = ~는 것\"",
     ],
     "footer": "오늘 to부정사를 이해하고 영어 포기하지 않기를"},

    {"type": "body",
     "title": "한국어의 '~는 것'",
     "content": [
         "공부하다 + 는 것 = 공부하는 것",
         "가다 + 는 것 = 가는 것",
         "쉬다 + 는 것 = 쉬는 것",
         "→ 동사가 '~는 것'을 만나면 명사처럼 됨",
     ]},

    {"type": "body",
     "title": "한국어 동사의 개수는?",
     "content": [
         "공부하다, 가다, 노력하다, 쉬다, ...",
         "어쩔티비, 갓생살다 같은 신조어도 동사",
         "동사 개수가 정확? 부정확?",
     ],
     "footer": "정답: *부정확* (셀 수 없을 만큼 많음)"},

    {"type": "comparison",
     "title": "영어의 'to + 동사'",
     "pairs": [
         ("공부하는 것", "to study"),
         ("가는 것", "to go"),
         ("노력하는 것", "to try"),
         ("쉬는 것", "to take a rest"),
     ]},

    {"type": "body",
     "title": "영어 동사도 부정확하게 많다",
     "content": [
         "신조어 *to google* (인터넷 검색하다)",
         "신조어 *to text* (문자 보내다)",
         "→ 영어 동사도 셀 수 없이 많음 (부정확)",
     ]},

    {"type": "hanja",
     "hanja": "不定詞",
     "breakdown": "不(아닐) + 定(정할) + 詞(말)",
     "meaning": "정해지지 않은 말 (to 뒤 동사가 너무 많아서)"},

    {"type": "body",
     "title": "발상의 관점",
     "content": [
         "옛날 사람들이 말을 만들 때 고민:",
         "\"동사의 의미는 살리고, 명사 자리에 넣고 싶다\"",
         "→ 한국어: '~는 것'",
         "→ 영어: 'to + 동사'",
     ],
     "footer": "to부정사 = 동사를 명사 자리에 앉히는 방법"},

    {"type": "body",
     "title": "to부정사가 들어가는 자리",
     "content": [
         "주어 자리: To meet you is great.",
         "목적어 자리: I want to sleep.",
         "보어 자리: My dream is to be a doctor.",
     ],
     "footer": "명사 자리 어디든 들어갈 수 있음"},

    {"type": "comparison",
     "title": "한국어 ↔ 영어 비교",
     "pairs": [
         ("자고 싶어", "I want to sleep."),
         ("쉬고 싶어", "I want to take a rest."),
         ("끝내야 돼", "I need to finish."),
         ("배우려고 해", "I'm trying to learn."),
         ("만나러 왔어", "I came to meet you."),
     ]},

    {"type": "mistake",
     "number": 1,
     "wrong": "I want sleep.",
     "right": "I want to sleep.",
     "reason": "want는 항상 to부정사. to를 빠뜨리면 안 됨."},

    {"type": "mistake",
     "number": 2,
     "wrong": "I want to sleeping.",
     "right": "I want to sleep.",
     "reason": "to 뒤에는 *동사 원형*만. -ing나 과거형 X."},

    {"type": "mistake",
     "number": 3,
     "wrong": "I came here meet you.",
     "right": "I came here to meet you.",
     "reason": "'~하러/~하기 위해' 목적도 to부정사."},

    {"type": "mistake",
     "number": 4,
     "wrong": "I plan going on a trip.",
     "right": "I plan to go on a trip.",
     "reason": "plan/decide/hope는 모두 to부정사만 받음."},

    {"type": "comparison",
     "title": "함정 동사: forget",
     "pairs": [
         ("forgot to bring (안 가져옴)", "I forgot to bring my umbrella."),
         ("forgot bringing (가져왔는데 깜빡)", "I forgot bringing my umbrella."),
     ]},

    {"type": "body",
     "title": "일상 회화 — 카페에서",
     "content": [
         "A: What do you want to order?",
         "B: I want to try the new iced latte.",
         "A: Good choice. I'd like to get a hot americano.",
     ]},

    {"type": "body",
     "title": "일상 회화 — 친구와 약속",
     "content": [
         "A: Do you want to grab dinner tonight?",
         "B: Sure! Where do you want to go?",
         "A: I'm trying to find a new pasta place.",
     ]},

    {"type": "quiz_q",
     "number": 1,
     "question": "to부정사가 동사를 어떤 품사로 변신시킨다고?",
     "options": ["명사", "형용사", "부사", "감탄사"]},

    {"type": "quiz_a",
     "number": 1,
     "answer": "명사",
     "explanation": "to + 동사 = 명사 역할. 그래서 주어/목적어/보어 자리에 들어감."},

    {"type": "quiz_q",
     "number": 2,
     "question": "다음 단어를 영어 어순으로 배열하면?",
     "example": "to / I / Korean / want / learn",
     "options": ["I want to learn Korean.",
                 "I to learn want Korean.",
                 "Want I to learn Korean.",
                 "Korean I want to learn."]},

    {"type": "quiz_a",
     "number": 2,
     "answer": "I want to learn Korean.",
     "explanation": "I(주어) + want(동사) + to learn Korean(목적어 = to부정사)."},

    {"type": "quiz_q",
     "number": 3,
     "question": "'My dream is to become a doctor'에서 to부정사 자리는?",
     "options": ["주어", "동사", "목적어", "보어"]},

    {"type": "quiz_a",
     "number": 3,
     "answer": "보어",
     "explanation": "My dream = to become a doctor. is 뒤에서 주어의 정체 보충 → 2형식."},

    {"type": "quiz_q",
     "number": 4,
     "question": "빈칸에 들어갈 단어는?",
     "example": "I want _____ try the new iced latte.",
     "options": ["to", "for", "of", "(없음)"]},

    {"type": "quiz_a",
     "number": 4,
     "answer": "to",
     "explanation": "want + to부정사 패턴. \"새 라떼를 시도해보고 싶어.\""},

    {"type": "quiz_q",
     "number": 5,
     "question": "부정사(不定詞)의 '不定'은?",
     "options": ["매우 많은", "정해지지 않은", "정확하지 않은", "정확한"]},

    {"type": "quiz_a",
     "number": 5,
     "answer": "정해지지 않은",
     "explanation": "不(아닐) + 定(정할) = 정해지지 않은. to 뒤 동사가 셀 수 없이 많아서."},

    {"type": "body",
     "title": "정리 + 다음 장 예고",
     "content": [
         "to + 동사 = '~는 것' (동사가 명사로 변신)",
         "주어/목적어/보어 자리에 들어감",
         "to 뒤 동사가 셀 수 없이 많아서 *不定詞*",
         "다음 장: 3장 동명사 — 같은 '~는 것'인데 왜 두 개?",
     ]},
]
