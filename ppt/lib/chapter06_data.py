"""Slide data for Chapter 6: 12시제 (Twelve Tenses) - 보스 챕터."""

SLIDES = [
    {"type": "title",
     "chapter_num": 6,
     "title": "12시제",
     "subtitle": "시점 × 상태 = 12 (한국어에 없는 \"완료\")"},

    {"type": "agenda",
     "items": [
         "한국어 시간은 3개뿐 (과거/현재/미래)",
         "영어는 시점 × 상태 매트릭스",
         "한자: 時制 / 完了 / 進行",
         "단순 과거 vs 현재완료 (최대 헷갈림)",
         "퀴즈 5문항"]},

    {"type": "body",
     "title": "12시제 표 보고 좌절한 적?",
     "content": [
         "현재완료, 과거완료, 미래완료...",
         "현재진행, 과거진행, 미래진행...",
         "이름만 12개. 머리가 멍해진다.",
     ],
     "footer": "근데 패턴 *3개*만 알면 다 풀려요"},

    {"type": "body",
     "title": "한국어는 시간을 어떻게?",
     "content": [
         "과거: 어제 김치를 *먹었다*",
         "현재: 지금 김치를 *먹는다*",
         "미래: 내일 김치를 *먹을 것이다*",
         "→ 3시점만 있음",
     ]},

    {"type": "body",
     "title": "그런데 이런 표현은?",
     "content": [
         "\"10년째 한국에서 살고 있어\"",
         "\"이미 저녁을 다 먹어 놨었어\"",
         "\"9시까지 보고서를 다 쓰고 있을 거야\"",
         "→ 한국어로는 *애매하고 길어*요",
     ]},

    {"type": "body",
     "title": "영어는 두 축으로 분해",
     "content": [
         "시점 (3): 과거 / 현재 / 미래",
         "상태 (4): 단순 / 진행 / 완료 / 완료진행",
         "→ 3 × 4 = *12시제*",
     ]},

    {"type": "hanja",
     "hanja": "時制",
     "breakdown": "時(때) + 制(규칙)",
     "meaning": "시간의 규칙"},

    {"type": "hanja",
     "hanja": "完了 / 進行",
     "breakdown": "完(완전할) + 了(마칠) / 進(나아갈) + 行(갈)",
     "meaning": "완전히 끝남 / 계속 나아감"},

    {"type": "body",
     "title": "발상의 관점",
     "content": [
         "옛날 사람들이 *언제 일어났는가*만으로 부족",
         "그 시점에 *끝났는지, 진행 중인지, 그 전에 완료*인지",
         "구분하고 싶었던 거예요",
         "→ 시점에 *상태* 축 추가 → 12시제",
     ]},

    {"type": "body",
     "title": "🕐 현재 시점 — 4가지",
     "content": [
         "단순: I eat (평소/습관)",
         "진행: I am eating (지금 진행 중)",
         "완료: I have eaten (지금까지 끝낸 / 경험)",
         "완료진행: I have been eating (과거부터 쭉)",
     ]},

    {"type": "body",
     "title": "🕑 과거 시점 — 4가지",
     "content": [
         "단순: I ate (그때 일어남)",
         "진행: I was eating (그때 진행 중)",
         "완료: I had eaten (그때 이전에 끝남)",
         "완료진행: I had been eating (그때까지 쭉)",
     ]},

    {"type": "body",
     "title": "🕓 미래 시점 — 4가지",
     "content": [
         "단순: I will eat (나중에)",
         "진행: I will be eating (그때 진행 중일 것)",
         "완료: I will have eaten (그때까지 끝나 있을 것)",
         "완료진행: I will have been eating (그때까지 쭉)",
     ]},

    {"type": "body",
     "title": "핵심 패턴 3개만!",
     "content": [
         "*진행* = be + 동사ing",
         "*완료* = have + 과거분사",
         "*완료진행* = have been + 동사ing",
         "→ 시점만 바꾸면 12시제 자동 완성",
     ]},

    {"type": "body",
     "title": "현재완료 — 한국인 최대 약점",
     "content": [
         "경험: I have visited Japan. (가본 적 있음)",
         "계속: I have lived here for 10 years. (지금도 삶)",
         "완료: I have finished. (이미 끝내놓음)",
         "→ 한국어로는 한 시제로 표현 어려움",
     ]},

    {"type": "comparison",
     "title": "단순 과거 vs 현재완료 (결정적 차이)",
     "pairs": [
         ("I lived in Korea for 10 years.", "= 지금은 안 산다 (떠남)"),
         ("I have lived in Korea for 10 years.", "= 지금도 산다 (계속)"),
         ("I ate breakfast.", "= 그냥 먹었음"),
         ("I have eaten breakfast.", "= 이미 먹었음 (안 배고픔)"),
     ]},

    {"type": "mistake",
     "number": 1,
     "wrong": "I lived in Korea for 10 years.  (지금도 산다면)",
     "right": "I have lived in Korea for 10 years.",
     "reason": "과거부터 지금까지 계속되면 *현재완료*. 단순 과거는 '떠난 후'."},

    {"type": "mistake",
     "number": 2,
     "wrong": "I have visited Japan 3 years ago.",
     "right": "I visited Japan 3 years ago.",
     "reason": "ago(~전)는 명확한 과거. *단순 과거*와만 짝."},

    {"type": "mistake",
     "number": 3,
     "wrong": "I have lived here since 5 years.",
     "right": "I have lived here for 5 years.  (또는 since 2020)",
     "reason": "for + 기간 / since + 시점. 짝꿍 외우기."},

    {"type": "mistake",
     "number": 4,
     "wrong": "By tomorrow, I will finish.  (정확도 약함)",
     "right": "By tomorrow, I will have finished.",
     "reason": "미래 *어떤 시점까지의 완료* → 미래완료가 정확."},

    {"type": "comparison",
     "title": "함정: have been vs had been (한 글자 차이!)",
     "pairs": [
         ("I have been working for 5 years.", "지금까지 5년째 일하고 있음"),
         ("I had been working when I quit.", "퇴사 시점까지 일해왔음"),
     ]},

    {"type": "body",
     "title": "since vs for 짝꿍",
     "content": [
         "for + 기간 — for 10 years / for 3 hours",
         "since + 시점 — since 2020 / since Monday",
         "for 10 years (10년 동안)",
         "since 2020 (2020년부터)",
     ]},

    {"type": "body",
     "title": "일상 회화 — 자기소개",
     "content": [
         "A: How long have you lived here?",
         "B: I've been living in Korea for 5 years.",
         "A: Have you been to Busan?",
         "B: Yes, I've visited a few times.",
     ],
     "footer": "*현재완료* 활용도 최고 — 한국인은 잘 안 쓰지만 자연스러움"},

    {"type": "body",
     "title": "일상 회화 — 약속 잡기",
     "content": [
         "A: What are you doing this weekend?",
         "B: I'm meeting a friend on Saturday.",
         "A: I'll be free on Sunday.",
     ],
     "footer": "예정된 미래 = 현재진행 자연스러움"},

    {"type": "quiz_q",
     "number": 1,
     "question": "영어 12시제 = ?",
     "options": ["시점 3 × 상태 4",
                 "단어 6 × 형태 2",
                 "주어 2 × 동사 6",
                 "현재 4 + 과거 4 + 미래 4 (다른 방식)"]},

    {"type": "quiz_a",
     "number": 1,
     "answer": "시점 3 × 상태 4",
     "explanation": "과거/현재/미래 × 단순/진행/완료/완료진행 = 12. 패턴 3개 외우면 끝."},

    {"type": "quiz_q",
     "number": 2,
     "question": "다음 단어를 영어 어순으로 배열하면?",
     "example": "for / lived / I / Korea / in / 10 years / have",
     "options": ["I have lived in Korea for 10 years.",
                 "I lived have Korea in for 10 years.",
                 "Have I lived in Korea for 10 years.",
                 "I have for 10 years lived in Korea."]},

    {"type": "quiz_a",
     "number": 2,
     "answer": "I have lived in Korea for 10 years.",
     "explanation": "현재완료 + for + 기간. 지금도 살고 있다는 의미."},

    {"type": "quiz_q",
     "number": 3,
     "question": "'By 8 pm, I will have finished my homework.' 무슨 시제?",
     "options": ["현재 완료", "과거 완료", "미래 완료", "미래 진행"]},

    {"type": "quiz_a",
     "number": 3,
     "answer": "미래 완료",
     "explanation": "*will have + 과거분사* = 미래완료. \"~까지 끝나 있을 것\"."},

    {"type": "quiz_q",
     "number": 4,
     "question": "빈칸에 들어갈 형태는?",
     "example": "Yes, I _____ _____ to Japan twice.",
     "options": ["have been", "had been", "will be", "am"]},

    {"type": "quiz_a",
     "number": 4,
     "answer": "have been",
     "explanation": "*경험*은 현재완료. \"두 번 가본 적 있어\". Have you ever been ~?"},

    {"type": "quiz_q",
     "number": 5,
     "question": "完了(완료)의 한자 뜻은?",
     "options": ["시작하다", "완전히 끝남", "계속 진행 중", "잠시 멈춤"]},

    {"type": "quiz_a",
     "number": 5,
     "answer": "완전히 끝남",
     "explanation": "完(완전할) + 了(마칠). 완료 시제 = 어떤 시점까지 끝나 있는 상태."},

    {"type": "body",
     "title": "정리 + 다음 장 예고",
     "content": [
         "12시제 = 시점(3) × 상태(4) 매트릭스",
         "패턴 3개: 진행(be+ing) / 완료(have+pp) / 완료진행(have been+ing)",
         "현재완료 = 과거가 *현재까지 연결*되는 일",
         "for+기간 / since+시점 / ago는 단순 과거",
         "다음 장: 7장 8품사 — 정리편!",
     ]},
]
