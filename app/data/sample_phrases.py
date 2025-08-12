"""
Sample phrases for the Language Barrier phrase bank
Top 20+ daily life phrases for foreign students in Japan
"""

SAMPLE_PHRASES = [
    # Shopping
    {
        "category": "shopping",
        "situation": "Asking for price",
        "japanese_text": "これはいくらですか？",
        "japanese_romaji": "Kore wa ikura desu ka?",
        "english_text": "How much is this?",
        "other_translations": {
            "nepali": "यो कति पर्छ?",
            "vietnamese": "Cái này giá bao nhiêu?"
        },
        "cultural_context": "Always use polite form (-desu) when talking to shop staff",
        "politeness_level": "polite",
        "priority": 10
    },
    {
        "category": "shopping",
        "situation": "Asking for a bag",
        "japanese_text": "袋をお願いします。",
        "japanese_romaji": "Fukuro wo onegaishimasu.",
        "english_text": "A bag, please.",
        "cultural_context": "Many stores charge for plastic bags now",
        "politeness_level": "polite",
        "priority": 9
    },
    {
        "category": "shopping",
        "situation": "Paying by card",
        "japanese_text": "カードで払えますか？",
        "japanese_romaji": "Kaado de haraemasu ka?",
        "english_text": "Can I pay by card?",
        "cultural_context": "Not all small shops accept cards",
        "politeness_level": "polite",
        "priority": 8
    },
    
    # Restaurant
    {
        "category": "restaurant",
        "situation": "Ordering water",
        "japanese_text": "お水をください。",
        "japanese_romaji": "Omizu wo kudasai.",
        "english_text": "Water, please.",
        "cultural_context": "Water is usually free at restaurants",
        "politeness_level": "polite",
        "priority": 10
    },
    {
        "category": "restaurant",
        "situation": "Asking for the bill",
        "japanese_text": "お会計をお願いします。",
        "japanese_romaji": "Okaikei wo onegaishimasu.",
        "english_text": "The bill, please.",
        "cultural_context": "Usually paid at the counter, not at the table",
        "politeness_level": "polite",
        "priority": 9
    },
    {
        "category": "restaurant",
        "situation": "Food allergy",
        "japanese_text": "アレルギーがあります。",
        "japanese_romaji": "Arerugii ga arimasu.",
        "english_text": "I have allergies.",
        "cultural_context": "Important to mention before ordering",
        "politeness_level": "polite",
        "priority": 8
    },
    
    # Transportation
    {
        "category": "transportation",
        "situation": "Asking for directions",
        "japanese_text": "すみません、駅はどこですか？",
        "japanese_romaji": "Sumimasen, eki wa doko desu ka?",
        "english_text": "Excuse me, where is the station?",
        "cultural_context": "Always start with 'sumimasen' to get attention politely",
        "politeness_level": "polite",
        "priority": 10
    },
    {
        "category": "transportation",
        "situation": "Buying a ticket",
        "japanese_text": "切符を一枚お願いします。",
        "japanese_romaji": "Kippu wo ichimai onegaishimasu.",
        "english_text": "One ticket, please.",
        "cultural_context": "IC cards are more convenient for frequent travel",
        "politeness_level": "polite",
        "priority": 8
    },
    
    # Medical
    {
        "category": "medical",
        "situation": "Feeling sick",
        "japanese_text": "具合が悪いです。",
        "japanese_romaji": "Guai ga warui desu.",
        "english_text": "I feel sick.",
        "cultural_context": "Bring your insurance card and residence card",
        "politeness_level": "polite",
        "priority": 9
    },
    {
        "category": "medical",
        "situation": "Having a headache",
        "japanese_text": "頭が痛いです。",
        "japanese_romaji": "Atama ga itai desu.",
        "english_text": "I have a headache.",
        "cultural_context": "Describe symptoms clearly to the doctor",
        "politeness_level": "polite",
        "priority": 7
    },
    
    # Office/Work
    {
        "category": "office",
        "situation": "Asking for help",
        "japanese_text": "手伝ってもらえませんか？",
        "japanese_romaji": "Tetsudatte moraemasen ka?",
        "english_text": "Could you help me?",
        "cultural_context": "Use humble form when asking for help",
        "politeness_level": "polite",
        "priority": 8
    },
    {
        "category": "office",
        "situation": "Taking a break",
        "japanese_text": "ちょっと休憩します。",
        "japanese_romaji": "Chotto kyuukei shimasu.",
        "english_text": "I'll take a short break.",
        "cultural_context": "Inform colleagues when taking breaks",
        "politeness_level": "casual",
        "priority": 6
    },
    
    # General/Emergency
    {
        "category": "general",
        "situation": "Apologizing",
        "japanese_text": "すみません。",
        "japanese_romaji": "Sumimasen.",
        "english_text": "I'm sorry/Excuse me.",
        "cultural_context": "Used for both apology and getting attention",
        "politeness_level": "polite",
        "priority": 10
    },
    {
        "category": "general",
        "situation": "Saying thank you",
        "japanese_text": "ありがとうございます。",
        "japanese_romaji": "Arigatou gozaimasu.",
        "english_text": "Thank you very much.",
        "cultural_context": "Always use the polite form with strangers",
        "politeness_level": "polite",
        "priority": 10
    },
    {
        "category": "general",
        "situation": "Not understanding",
        "japanese_text": "わかりません。",
        "japanese_romaji": "Wakarimasen.",
        "english_text": "I don't understand.",
        "cultural_context": "Don't be afraid to say you don't understand",
        "politeness_level": "polite",
        "priority": 9
    },
    {
        "category": "general",
        "situation": "Asking to repeat",
        "japanese_text": "もう一度お願いします。",
        "japanese_romaji": "Mou ichido onegaishimasu.",
        "english_text": "One more time, please.",
        "cultural_context": "People will usually speak slower if you ask",
        "politeness_level": "polite",
        "priority": 9
    },
    
    # Emergency
    {
        "category": "emergency",
        "situation": "Calling for help",
        "japanese_text": "助けてください！",
        "japanese_romaji": "Tasukete kudasai!",
        "english_text": "Help me, please!",
        "cultural_context": "Emergency numbers: Police 110, Fire/Ambulance 119",
        "politeness_level": "urgent",
        "priority": 10
    },
    {
        "category": "emergency",
        "situation": "Calling police",
        "japanese_text": "警察を呼んでください。",
        "japanese_romaji": "Keisatsu wo yonde kudasai.",
        "english_text": "Please call the police.",
        "cultural_context": "Use 110 for police emergencies",
        "politeness_level": "urgent",
        "priority": 8
    },
    
    # Accommodation
    {
        "category": "accommodation",
        "situation": "Checking in",
        "japanese_text": "チェックインをお願いします。",
        "japanese_romaji": "Chekku-in wo onegaishimasu.",
        "english_text": "Check-in, please.",
        "cultural_context": "Have your reservation confirmation ready",
        "politeness_level": "polite",
        "priority": 7
    },
    {
        "category": "accommodation",
        "situation": "WiFi password",
        "japanese_text": "WiFiのパスワードを教えてください。",
        "japanese_romaji": "WiFi no pasuwaado wo oshiete kudasai.",
        "english_text": "Please tell me the WiFi password.",
        "cultural_context": "Most hotels provide free WiFi",
        "politeness_level": "polite",
        "priority": 6
    }
] 