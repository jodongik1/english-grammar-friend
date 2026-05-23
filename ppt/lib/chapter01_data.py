"""Slide data for Chapter 1: 영어 문장 구조 (Sentence Structure)."""

SLIDES = [
    {"type": "title",
     "chapter_num": 1,
     "title": "영어 문장 구조",
     "subtitle": "1~5형식, 자리가 곧 의미"},

    {"type": "agenda",
     "items": [
         "한국어는 어순이 자유롭다",
         "영어는 자리가 곧 의미",
         "1~5형식 한눈에",
         "흔한 실수 5가지",
         "퀴즈 5문항"]},

    {"type": "body",
     "title": "단어는 다 아는데 왜 문장이 안 되지?",
     "content": [
         "새로 사귄 외국인 펜팔 친구에게 보낸 첫 메시지,",
         '"Apple eats me yesterday." (어제 사과 먹었어!)',
         '그랬더니 친구가 "사과가 널 잡아먹었다고?!"라며 깜짝 놀랐대요.',
     ],
     "footer": "원인: 한국어 어순 버릇대로 영어 단어만 나열했기 때문!"},

    {"type": "body",
     "title": "한국어는 단어를 어디 놓아도 통한다",
     "content": [
         "철수가 사과를 먹는다",
         "사과를 철수가 먹는다",
         "먹는다 철수가 사과를",
         "→ 셋 다 의미가 통합니다",
     ],
     "footer": "비밀: 조사(~가, ~를)가 역할 표시"},

    {"type": "body",
     "title": "그럼 영어는?",
     "content": [
         '"Cheolsu eats an apple." vs "An apple eats Cheolsu."',
         "→ 의미가 완전히 달라집니다",
         "왜?",
     ],
     "footer": "조사가 없는 영어는 '자리'로 역할을 표시"},

    {"type": "body",
     "title": "영어는 자리가 곧 역할",
     "content": [
         "조사가 없는 영어는 *단어가 놓이는 자리*가 조사를 대신함",
         "동사 앞 = 행동의 주인 (주어)",
         "동사 뒤 = 행동의 대상 (목적어/보어)",
     ],
     "footer": "발상: 조사가 없는 영어는 자리를 고정해서 약속함"},

    {"type": "hanja",
     "hanja": "主語 / 動詞",
     "breakdown": "主(주인) + 語(말) / 動(움직임) + 詞(말)",
     "meaning": "주인이 되는 말 / 움직임을 나타내는 말"},

    {"type": "hanja",
     "hanja": "目的語 / 補語",
     "breakdown": "目(눈) + 的(과녁) + 語 / 補(보탤) + 語",
     "meaning": "동사가 겨냥하는 대상 / 상태를 보충하는 말"},

    {"type": "body",
     "title": "1형식 — S + V",
     "content": [
         "주인공 + 행동 (대상 없음)",
         "I run.",
         "She slept.",
         "Let's go.",
     ],
     "footer": "동사 뒤에 *목적어가 필요 없는* 동사들"},

    {"type": "body",
     "title": "2형식 — S + V + C (보어)",
     "content": [
         "주어의 상태/정체를 보충하는 단어가 필요",
         "I am a student.",
         "You look tired.",
         "This tastes good.",
     ],
     "footer": "보어는 *주어 = ?*의 ? 자리를 채워줌"},

    {"type": "body",
     "title": "3형식 — S + V + O (목적어)",
     "content": [
         "주인공이 *무언가를* 한다",
         "I love you.",
         "I want kimchi.",
         "She is learning Korean.",
     ],
     "footer": "일상 영어의 대부분이 3형식"},

    {"type": "body",
     "title": "4형식 — S + V + IO + DO",
     "content": [
         "누구에게 + 무엇을 (목적어 두 개)",
         "I gave him a book.",
         "Mom sent me money.",
         "Tell me a secret.",
     ],
     "footer": "받는 사람이 먼저, 주는 것이 나중"},

    {"type": "body",
     "title": "5형식 — S + V + O + OC",
     "content": [
         "*누군가를 어떤 상태로* 만든다",
         "It made me happy.",
         "People call him a genius.",
         "I found her amazing.",
     ],
     "footer": "목적격 보어: 목적어 = ?의 ? 자리"},

    {"type": "comparison",
     "title": "5형식 한눈에",
     "pairs": [
         ("1형식 (S+V)", "I run."),
         ("2형식 (S+V+C)", "I am happy."),
         ("3형식 (S+V+O)", "I love you."),
         ("4형식 (S+V+IO+DO)", "I gave him a book."),
         ("5형식 (S+V+O+OC)", "It made me happy."),
     ]},

    {"type": "mistake",
     "number": 1,
     "wrong": "Apple eats me.",
     "right": "I eat an apple.",
     "reason": "영어는 자리가 곧 의미. 자리 바꾸면 의미 뒤집힘."},

    {"type": "mistake",
     "number": 2,
     "wrong": "I student.",
     "right": "I am a student.",
     "reason": "영어 문장은 *반드시* 동사가 있어야 함."},

    {"type": "mistake",
     "number": 3,
     "wrong": "He is goes to school.",
     "right": "He goes to school.  (또는 He is going to school.)",
     "reason": "be동사 + 일반동사 동시 사용 X. 본동사는 하나만."},

    {"type": "mistake",
     "number": 4,
     "wrong": "I gave a book him.",
     "right": "I gave him a book.",
     "reason": "4형식은 받는 사람 먼저, 주는 것 나중."},

    {"type": "mistake",
     "number": 5,
     "wrong": "It made me.  (보어 누락)",
     "right": "It made me happy.",
     "reason": "5형식은 목적어의 상태(보어)가 필요."},

    {"type": "comparison",
     "title": "함정: 같은 모양, 다른 형식",
     "pairs": [
         ("그에게 샌드위치를 만들어줌", "I made him a sandwich. (4형식)"),
         ("그를 선생으로 만듬", "I made him a teacher. (5형식)"),
     ]},

    {"type": "body",
     "title": "일상 회화 — 카페 주문 (3형식)",
     "content": [
         "A: What do you want?",
         "B: I want an iced americano.",
         "A: I'll have the same thing.",
     ],
     "footer": "주문은 거의 항상 3형식 (S + V + O)"},

    {"type": "body",
     "title": "일상 회화 — 외모/기분 (2형식)",
     "content": [
         "A: You look tired today.",
         "B: Yeah, I am exhausted.",
         "A: This coffee tastes really good though.",
     ],
     "footer": "look/feel/taste 뒤에는 보어 (형용사)"},

    {"type": "quiz_q",
     "number": 1,
     "question": "다음 문장은 몇 형식일까요?",
     "example": "You look tired today.",
     "options": ["1형식 (S+V)", "2형식 (S+V+C)", "3형식 (S+V+O)", "5형식 (S+V+O+OC)"]},

    {"type": "quiz_a",
     "number": 1,
     "answer": "2형식 (S+V+C)",
     "explanation": "look은 상태를 나타내는 동사. tired는 주어 You의 상태를 보충하는 보어. \"You = tired\"."},

    {"type": "quiz_q",
     "number": 2,
     "question": "빈칸에 들어갈 동사는?",
     "example": "I'll _____ you an iced latte.",
     "options": ["buy / get", "buying", "to buy", "bought yesterday"]},

    {"type": "quiz_a",
     "number": 2,
     "answer": "buy / get",
     "explanation": "4형식 (S+V+IO+DO). 너에게(IO) 라떼를(DO) 사준다(V). 동사 원형 buy/get이 자연스러움."},

    {"type": "quiz_q",
     "number": 3,
     "question": "한국어와 영어 어순 차이의 비밀은?",
     "options": ["조사 vs 자리", "단어 수 vs 글자 수",
                 "성조 vs 강세", "발음 vs 표기"]},

    {"type": "quiz_a",
     "number": 3,
     "answer": "조사 vs 자리",
     "explanation": "한국어는 조사(~가, ~를)가 역할 표시. 영어는 자리가 역할 표시."},

    {"type": "quiz_q",
     "number": 4,
     "question": "'I made him a teacher'는 무슨 뜻?",
     "options": [
         "그에게 선생을 만들어줬다 (4형식)",
         "그를 선생으로 만들었다 (5형식)",
         "그를 위해 책을 만들었다",
         "그를 가르쳤다"]},

    {"type": "quiz_a",
     "number": 4,
     "answer": "그를 선생으로 만들었다 (5형식)",
     "explanation": "him = a teacher 관계. 목적어 him의 새 정체(보어). 5형식 (S+V+O+OC)."},

    {"type": "quiz_q",
     "number": 5,
     "question": "보어(補語)의 한자 '補'는 무슨 뜻?",
     "options": ["보배 (귀중하다)", "보태다 (보충하다)",
                 "보호하다 (지키다)", "보내다 (전송)"]},

    {"type": "quiz_a",
     "number": 5,
     "answer": "보태다 (보충하다)",
     "explanation": "보어는 주어/목적어의 상태를 *보충*해주는 말. 補(보탤 보) + 語(말 어)."},

    {"type": "body",
     "title": "정리 + 다음 장 예고",
     "content": [
         "한국어 = 조사로 역할 표시 (어순 자유)",
         "영어 = 자리로 역할 표시 (어순 고정)",
         "영어 문장은 5형식 골격으로 이루어짐",
         "다음 장: 2장 to부정사 — 동사를 명사로 변신",
     ]},
]
