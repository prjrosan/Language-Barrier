"""
JLPT Kanji Data - N5 to N1
Essential kanji characters for Japanese language learning
Created by Praja Rosan
"""

JLPT_KANJI_DATA = {
    "N5": [
        {
            "character": "人",
            "stroke_count": 2,
            "onyomi": ["ジン", "ニン"],
            "kunyomi": ["ひと"],
            "meanings": ["person", "human"],
            "mnemonics": "Looks like a person walking with two legs",
            "radical": "人",
            "components": ["人"],
            "vocabulary_examples": [
                {"word": "人", "reading": "ひと", "meaning": "person"},
                {"word": "日本人", "reading": "にほんじん", "meaning": "Japanese person"},
                {"word": "外国人", "reading": "がいこくじん", "meaning": "foreigner"},
                {"word": "人気", "reading": "にんき", "meaning": "popularity"}
            ],
            "sentence_examples": [
                {"jp": "あの人は先生です。", "en": "That person is a teacher."},
                {"jp": "人がたくさんいます。", "en": "There are many people."}
            ],
            "frequency_rank": 5,
            "difficulty_score": 1.0
        },
        {
            "character": "日",
            "stroke_count": 4,
            "onyomi": ["ニチ", "ジツ"],
            "kunyomi": ["ひ", "か"],
            "meanings": ["day", "sun"],
            "mnemonics": "Originally a circle (sun) that became a rectangle",
            "radical": "日",
            "components": ["日"],
            "vocabulary_examples": [
                {"word": "日", "reading": "ひ", "meaning": "day"},
                {"word": "今日", "reading": "きょう", "meaning": "today"},
                {"word": "日本", "reading": "にほん", "meaning": "Japan"},
                {"word": "毎日", "reading": "まいにち", "meaning": "every day"}
            ],
            "sentence_examples": [
                {"jp": "今日はいい日ですね。", "en": "Today is a good day."},
                {"jp": "日本語を勉強します。", "en": "I study Japanese."}
            ],
            "frequency_rank": 1,
            "difficulty_score": 1.0
        },
        {
            "character": "本",
            "stroke_count": 5,
            "onyomi": ["ホン"],
            "kunyomi": ["もと"],
            "meanings": ["book", "origin", "main"],
            "mnemonics": "A tree (木) with a line through it showing the root/origin",
            "radical": "木",
            "components": ["木", "一"],
            "vocabulary_examples": [
                {"word": "本", "reading": "ほん", "meaning": "book"},
                {"word": "日本", "reading": "にほん", "meaning": "Japan"},
                {"word": "本当", "reading": "ほんとう", "meaning": "really, truly"},
                {"word": "基本", "reading": "きほん", "meaning": "basics"}
            ],
            "sentence_examples": [
                {"jp": "面白い本を読みました。", "en": "I read an interesting book."},
                {"jp": "日本に住んでいます。", "en": "I live in Japan."}
            ],
            "frequency_rank": 15,
            "difficulty_score": 2.0
        }
    ],
    "N4": [
        {
            "character": "会",
            "stroke_count": 6,
            "onyomi": ["カイ", "エ"],
            "kunyomi": ["あ-う"],
            "meanings": ["meet", "meeting", "association"],
            "mnemonics": "People gathering under a roof to meet",
            "radical": "人",
            "components": ["人", "云"],
            "vocabulary_examples": [
                {"word": "会う", "reading": "あう", "meaning": "to meet"},
                {"word": "会社", "reading": "かいしゃ", "meaning": "company"},
                {"word": "会話", "reading": "かいわ", "meaning": "conversation"},
                {"word": "教会", "reading": "きょうかい", "meaning": "church"}
            ],
            "sentence_examples": [
                {"jp": "友達と会いました。", "en": "I met with my friend."},
                {"jp": "会社で働いています。", "en": "I work at a company."}
            ],
            "frequency_rank": 35,
            "difficulty_score": 4.0
        },
        {
            "character": "思",
            "stroke_count": 9,
            "onyomi": ["シ"],
            "kunyomi": ["おも-う"],
            "meanings": ["think", "thought"],
            "mnemonics": "Field (田) above heart (心) - thinking with heart and mind",
            "radical": "心",
            "components": ["田", "心"],
            "vocabulary_examples": [
                {"word": "思う", "reading": "おもう", "meaning": "to think"},
                {"word": "思い出", "reading": "おもいで", "meaning": "memory"},
                {"word": "意思", "reading": "いし", "meaning": "will, intention"},
                {"word": "思想", "reading": "しそう", "meaning": "thought, idea"}
            ],
            "sentence_examples": [
                {"jp": "日本語は難しいと思います。", "en": "I think Japanese is difficult."},
                {"jp": "楽しい思い出がたくさんあります。", "en": "I have many fun memories."}
            ],
            "frequency_rank": 45,
            "difficulty_score": 5.0
        }
    ],
    "N3": [
        {
            "character": "議",
            "stroke_count": 20,
            "onyomi": ["ギ"],
            "kunyomi": [],
            "meanings": ["discussion", "debate"],
            "mnemonics": "Words (言) that are righteous (義) in discussion",
            "radical": "言",
            "components": ["言", "義"],
            "vocabulary_examples": [
                {"word": "会議", "reading": "かいぎ", "meaning": "meeting, conference"},
                {"word": "議論", "reading": "ぎろん", "meaning": "discussion, argument"},
                {"word": "国会議員", "reading": "こっかいぎいん", "meaning": "member of parliament"},
                {"word": "議題", "reading": "ぎだい", "meaning": "agenda, topic"}
            ],
            "sentence_examples": [
                {"jp": "重要な会議があります。", "en": "There is an important meeting."},
                {"jp": "この問題について議論しましょう。", "en": "Let's discuss this problem."}
            ],
            "frequency_rank": 180,
            "difficulty_score": 7.0
        },
        {
            "character": "決",
            "stroke_count": 7,
            "onyomi": ["ケツ"],
            "kunyomi": ["き-める", "き-まる"],
            "meanings": ["decide", "determine"],
            "mnemonics": "Water (氵) that cuts through decisively",
            "radical": "氵",
            "components": ["氵", "夬"],
            "vocabulary_examples": [
                {"word": "決める", "reading": "きめる", "meaning": "to decide"},
                {"word": "決定", "reading": "けってい", "meaning": "decision"},
                {"word": "解決", "reading": "かいけつ", "meaning": "solution"},
                {"word": "決心", "reading": "けっしん", "meaning": "determination"}
            ],
            "sentence_examples": [
                {"jp": "明日のスケジュールを決めます。", "en": "I'll decide tomorrow's schedule."},
                {"jp": "問題が解決しました。", "en": "The problem was solved."}
            ],
            "frequency_rank": 120,
            "difficulty_score": 6.0
        }
    ],
    "N2": [
        {
            "character": "承",
            "stroke_count": 8,
            "onyomi": ["ショウ"],
            "kunyomi": ["うけたまわ-る"],
            "meanings": ["receive", "accept", "undertake"],
            "mnemonics": "Three hands (手) receiving something",
            "radical": "手",
            "components": ["手", "乙"],
            "vocabulary_examples": [
                {"word": "承認", "reading": "しょうにん", "meaning": "approval, recognition"},
                {"word": "承諾", "reading": "しょうだく", "meaning": "consent, agreement"},
                {"word": "了承", "reading": "りょうしょう", "meaning": "understanding, acknowledgment"},
                {"word": "継承", "reading": "けいしょう", "meaning": "inheritance, succession"}
            ],
            "sentence_examples": [
                {"jp": "提案が承認されました。", "en": "The proposal was approved."},
                {"jp": "その条件を承諾します。", "en": "I accept those conditions."}
            ],
            "frequency_rank": 350,
            "difficulty_score": 8.0
        },
        {
            "character": "獲",
            "stroke_count": 17,
            "onyomi": ["カク"],
            "kunyomi": ["え-る"],
            "meanings": ["acquire", "obtain", "catch"],
            "mnemonics": "Beast (犭) that can be caught/obtained",
            "radical": "犭",
            "components": ["犭", "隻"],
            "vocabulary_examples": [
                {"word": "獲得", "reading": "かくとく", "meaning": "acquisition, obtaining"},
                {"word": "捕獲", "reading": "ほかく", "meaning": "capture, seizure"},
                {"word": "獲物", "reading": "えもの", "meaning": "prey, catch"},
                {"word": "収獲", "reading": "しゅうかく", "meaning": "harvest"}
            ],
            "sentence_examples": [
                {"jp": "新しい技術を獲得しました。", "en": "I acquired new technology."},
                {"jp": "金メダルを獲得した。", "en": "They won a gold medal."}
            ],
            "frequency_rank": 420,
            "difficulty_score": 8.5
        }
    ],
    "N1": [
        {
            "character": "憂",
            "stroke_count": 15,
            "onyomi": ["ユウ"],
            "kunyomi": ["うれ-える", "うれ-い"],
            "meanings": ["melancholy", "worry", "anxiety"],
            "mnemonics": "Head (頁) with heart (心) showing mental anguish",
            "radical": "心",
            "components": ["頁", "心"],
            "vocabulary_examples": [
                {"word": "憂鬱", "reading": "ゆううつ", "meaning": "depression, melancholy"},
                {"word": "憂慮", "reading": "ゆうりょ", "meaning": "concern, anxiety"},
                {"word": "憂国", "reading": "ゆうこく", "meaning": "patriotic concern"},
                {"word": "杞憂", "reading": "きゆう", "meaning": "groundless fear"}
            ],
            "sentence_examples": [
                {"jp": "将来を憂えている。", "en": "I'm worried about the future."},
                {"jp": "憂鬱な気分だ。", "en": "I'm in a melancholy mood."}
            ],
            "frequency_rank": 1200,
            "difficulty_score": 9.5
        },
        {
            "character": "鬱",
            "stroke_count": 29,
            "onyomi": ["ウツ"],
            "kunyomi": ["うっ-する"],
            "meanings": ["depression", "gloom"],
            "mnemonics": "Complex character representing mental complexity and depression",
            "radical": "鬯",
            "components": ["林", "缶", "彡"],
            "vocabulary_examples": [
                {"word": "憂鬱", "reading": "ゆううつ", "meaning": "depression, melancholy"},
                {"word": "鬱病", "reading": "うつびょう", "meaning": "depression (illness)"},
                {"word": "鬱屈", "reading": "うっくつ", "meaning": "pent-up resentment"},
                {"word": "鬱積", "reading": "うっせき", "meaning": "accumulation"}
            ],
            "sentence_examples": [
                {"jp": "鬱な気持ちになった。", "en": "I became depressed."},
                {"jp": "ストレスが鬱積している。", "en": "Stress is accumulating."}
            ],
            "frequency_rank": 1500,
            "difficulty_score": 10.0
        }
    ]
} 