"""
JLPT Grammar Data - N5 to N1
Comprehensive grammar patterns for Japanese language learning
Created by Praja Rosan
"""

JLPT_GRAMMAR_DATA = {
    "N5": [
        {
            "pattern": "です/である",
            "structure": "[Noun] + です/である",
            "meaning": "to be (polite/formal)",
            "usage": "Basic copula for polite and formal speech",
            "example_sentences": [
                {"jp": "私は学生です。", "en": "I am a student.", "highlight": "です"},
                {"jp": "これは本です。", "en": "This is a book.", "highlight": "です"},
                {"jp": "今日は月曜日です。", "en": "Today is Monday.", "highlight": "です"}
            ],
            "practice_questions": [
                {
                    "question": "私は先生___。",
                    "options": ["です", "である", "だ", "なのです"],
                    "correct": 0,
                    "explanation": "です is the polite form of the copula"
                }
            ],
            "common_mistakes": ["Using だ in polite situations", "Forgetting です at the end"],
            "frequency_score": 10.0,
            "difficulty_rating": 1.0,
            "tags": ["copula", "polite", "basic"]
        },
        {
            "pattern": "〜ている",
            "structure": "[Verb stem] + て + いる",
            "meaning": "continuous action, state, or habitual action",
            "usage": "Indicates ongoing actions or states",
            "example_sentences": [
                {"jp": "今、勉強しています。", "en": "I am studying now.", "highlight": "しています"},
                {"jp": "毎日日本語を読んでいます。", "en": "I read Japanese every day.", "highlight": "読んでいます"},
                {"jp": "彼は働いています。", "en": "He is working.", "highlight": "働いています"}
            ],
            "practice_questions": [
                {
                    "question": "今、何を___いますか。",
                    "options": ["して", "され", "し", "する"],
                    "correct": 0,
                    "explanation": "して + いる forms the continuous aspect"
                }
            ],
            "related_patterns": ["〜た", "〜ていた"],
            "frequency_score": 9.5,
            "difficulty_rating": 3.0,
            "tags": ["continuous", "present", "aspect"]
        },
        {
            "pattern": "〜たことがある",
            "structure": "[Verb past form] + ことがある",
            "meaning": "to have experienced doing something",
            "usage": "Express past experience",
            "example_sentences": [
                {"jp": "日本に行ったことがあります。", "en": "I have been to Japan.", "highlight": "行ったことがあります"},
                {"jp": "寿司を食べたことがありますか。", "en": "Have you ever eaten sushi?", "highlight": "食べたことがありますか"},
                {"jp": "富士山を見たことがある。", "en": "I have seen Mt. Fuji.", "highlight": "見たことがある"}
            ],
            "practice_questions": [
                {
                    "question": "納豆を___ことがありますか。",
                    "options": ["食べた", "食べて", "食べる", "食べ"],
                    "correct": 0,
                    "explanation": "Use past form before ことがある"
                }
            ],
            "frequency_score": 8.0,
            "difficulty_rating": 4.0,
            "tags": ["experience", "past", "perfect"]
        }
    ],
    "N4": [
        {
            "pattern": "〜てもらう",
            "structure": "[Verb te-form] + もらう",
            "meaning": "to receive a favor (someone does something for me)",
            "usage": "Express receiving help or favors from others",
            "example_sentences": [
                {"jp": "先生に教えてもらいました。", "en": "I was taught by the teacher.", "highlight": "教えてもらいました"},
                {"jp": "友達に手伝ってもらった。", "en": "I had my friend help me.", "highlight": "手伝ってもらった"},
                {"jp": "母に料理を作ってもらう。", "en": "I have my mother cook for me.", "highlight": "作ってもらう"}
            ],
            "practice_questions": [
                {
                    "question": "弟に宿題を___もらった。",
                    "options": ["して", "やって", "手伝って", "見て"],
                    "correct": 2,
                    "explanation": "手伝って means 'to help' in te-form"
                }
            ],
            "related_patterns": ["〜てくれる", "〜てあげる"],
            "frequency_score": 7.5,
            "difficulty_rating": 5.0,
            "tags": ["receiving", "favor", "beneficiary"]
        },
        {
            "pattern": "〜ば",
            "structure": "[Verb conditional form] + ば",
            "meaning": "if, when (conditional)",
            "usage": "Express conditions and hypothetical situations",
            "example_sentences": [
                {"jp": "雨が降れば、家にいます。", "en": "If it rains, I'll stay home.", "highlight": "降れば"},
                {"jp": "時間があれば、映画を見ます。", "en": "If I have time, I'll watch a movie.", "highlight": "あれば"},
                {"jp": "安ければ、買います。", "en": "If it's cheap, I'll buy it.", "highlight": "安ければ"}
            ],
            "practice_questions": [
                {
                    "question": "明日晴れ___、ピクニックに行きましょう。",
                    "options": ["れば", "たら", "なら", "と"],
                    "correct": 0,
                    "explanation": "晴れれば is the conditional form of 晴れる"
                }
            ],
            "frequency_score": 8.5,
            "difficulty_rating": 6.0,
            "tags": ["conditional", "if", "hypothesis"]
        }
    ],
    "N3": [
        {
            "pattern": "〜ところ",
            "structure": "[Verb] + ところ",
            "meaning": "just about to, in the process of, just finished",
            "usage": "Express timing of actions",
            "example_sentences": [
                {"jp": "今、出かけるところです。", "en": "I'm just about to go out.", "highlight": "出かけるところです"},
                {"jp": "宿題をしているところでした。", "en": "I was in the process of doing homework.", "highlight": "しているところでした"},
                {"jp": "ご飯を食べたところです。", "en": "I just finished eating.", "highlight": "食べたところです"}
            ],
            "practice_questions": [
                {
                    "question": "今、家に帰る___です。",
                    "options": ["ところ", "とき", "あいだ", "まえ"],
                    "correct": 0,
                    "explanation": "ところ indicates 'about to' with present tense verbs"
                }
            ],
            "frequency_score": 7.0,
            "difficulty_rating": 6.5,
            "tags": ["timing", "aspect", "process"]
        },
        {
            "pattern": "〜はずだ",
            "structure": "[Verb/Adjective] + はずだ",
            "meaning": "should be, is expected to be",
            "usage": "Express expectations based on reasoning",
            "example_sentences": [
                {"jp": "彼はもう来ているはずです。", "en": "He should be here already.", "highlight": "来ているはずです"},
                {"jp": "この道を行けば、駅があるはずだ。", "en": "If you go this way, there should be a station.", "highlight": "あるはずだ"},
                {"jp": "明日は晴れるはずです。", "en": "It should be sunny tomorrow.", "highlight": "晴れるはずです"}
            ],
            "practice_questions": [
                {
                    "question": "電車はもう出た___だ。",
                    "options": ["はず", "ばかり", "ところ", "わけ"],
                    "correct": 0,
                    "explanation": "はずだ expresses expectation based on reasoning"
                }
            ],
            "frequency_score": 6.5,
            "difficulty_rating": 7.0,
            "tags": ["expectation", "reasoning", "modal"]
        }
    ],
    "N2": [
        {
            "pattern": "〜に違いない",
            "structure": "[Verb/Adjective] + に違いない",
            "meaning": "must be, no doubt, certainly",
            "usage": "Express strong conviction or certainty",
            "example_sentences": [
                {"jp": "彼は天才に違いない。", "en": "He must be a genius.", "highlight": "天才に違いない"},
                {"jp": "この答えは正しいに違いありません。", "en": "This answer must be correct.", "highlight": "正しいに違いありません"},
                {"jp": "雨が降るに違いない。", "en": "It will definitely rain.", "highlight": "降るに違いない"}
            ],
            "practice_questions": [
                {
                    "question": "あの人は有名な俳優___違いない。",
                    "options": ["に", "と", "で", "を"],
                    "correct": 0,
                    "explanation": "に違いない requires に particle"
                }
            ],
            "frequency_score": 5.5,
            "difficulty_rating": 7.5,
            "tags": ["certainty", "conviction", "modal"]
        },
        {
            "pattern": "〜かのようだ",
            "structure": "[Verb/Adjective] + かのようだ",
            "meaning": "as if, as though",
            "usage": "Express something that appears to be like something else",
            "example_sentences": [
                {"jp": "彼は何も知らないかのように振る舞った。", "en": "He acted as if he knew nothing.", "highlight": "知らないかのように"},
                {"jp": "まるで夢を見ているかのようだった。", "en": "It was as if I was dreaming.", "highlight": "見ているかのようだった"},
                {"jp": "子供のように無邪気だ。", "en": "Innocent as if a child.", "highlight": "子供のように"}
            ],
            "practice_questions": [
                {
                    "question": "彼は王様___ように話す。",
                    "options": ["か", "が", "の", "を"],
                    "correct": 2,
                    "explanation": "Use の before ように for simile expressions"
                }
            ],
            "frequency_score": 5.0,
            "difficulty_rating": 8.0,
            "tags": ["simile", "appearance", "metaphor"]
        }
    ],
    "N1": [
        {
            "pattern": "〜をものともせずに",
            "structure": "[Noun] + をものともせずに",
            "meaning": "in spite of, not being deterred by",
            "usage": "Express doing something despite obstacles",
            "example_sentences": [
                {"jp": "雨をものともせずに試合を続けた。", "en": "They continued the game in spite of the rain.", "highlight": "雨をものともせずに"},
                {"jp": "困難をものともせず挑戦し続けた。", "en": "He kept challenging without being deterred by difficulties.", "highlight": "困難をものともせず"},
                {"jp": "批判をものともせずに自分の信念を貫いた。", "en": "He stuck to his beliefs despite criticism.", "highlight": "批判をものともせずに"}
            ],
            "practice_questions": [
                {
                    "question": "嵐___ものともせずに山を登った。",
                    "options": ["を", "に", "で", "が"],
                    "correct": 0,
                    "explanation": "をものともせず requires を particle"
                }
            ],
            "frequency_score": 2.5,
            "difficulty_rating": 9.5,
            "tags": ["literary", "formal", "persistence"]
        },
        {
            "pattern": "〜に即して",
            "structure": "[Noun] + に即して",
            "meaning": "in accordance with, based on",
            "usage": "Express acting according to rules or principles",
            "example_sentences": [
                {"jp": "法律に即して判断する。", "en": "Judge in accordance with the law.", "highlight": "法律に即して"},
                {"jp": "現実に即した計画を立てる。", "en": "Make a plan based on reality.", "highlight": "現実に即した"},
                {"jp": "時代に即した教育が必要だ。", "en": "Education suited to the times is necessary.", "highlight": "時代に即した"}
            ],
            "practice_questions": [
                {
                    "question": "規則___即して行動してください。",
                    "options": ["に", "を", "で", "と"],
                    "correct": 0,
                    "explanation": "に即して requires に particle"
                }
            ],
            "frequency_score": 3.0,
            "difficulty_rating": 9.0,
            "tags": ["formal", "accordance", "business"]
        }
    ]
} 