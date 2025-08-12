from sqlalchemy import Column, Integer, String, Text, DateTime, Float, Boolean, ForeignKey, JSON, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.models.database import Base
from datetime import datetime
from typing import Optional, Dict, Any
import enum


class JLPTLevel(enum.Enum):
    N5 = "N5"
    N4 = "N4"
    N3 = "N3"
    N2 = "N2"
    N1 = "N1"


class QuestionType(enum.Enum):
    GRAMMAR = "grammar"
    LISTENING = "listening"
    KANJI = "kanji"
    VOCABULARY = "vocabulary"
    READING = "reading"


class DifficultyLevel(enum.Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"


class JLPTGrammar(Base):
    """JLPT Grammar points and patterns"""
    __tablename__ = "jlpt_grammar"
    
    id = Column(Integer, primary_key=True, index=True)
    level = Column(Enum(JLPTLevel), nullable=False, index=True)
    
    # Grammar pattern
    pattern = Column(String(200), nullable=False)  # e.g., "〜ている", "〜たことがある"
    structure = Column(Text, nullable=False)  # Detailed structure explanation
    meaning = Column(Text, nullable=False)  # English meaning
    usage = Column(Text, nullable=False)  # When and how to use
    
    # Examples
    example_sentences = Column(JSON, nullable=False)  # [{"jp": "...", "en": "...", "highlight": "..."}]
    
    # Practice
    practice_questions = Column(JSON, nullable=True)  # Multiple choice questions
    common_mistakes = Column(JSON, nullable=True)  # Common errors students make
    
    # Related grammar
    related_patterns = Column(JSON, nullable=True)  # Similar or related grammar
    prerequisites = Column(JSON, nullable=True)  # Grammar needed before this
    
    # Metadata
    frequency_score = Column(Float, default=0.0)  # How often used in real Japanese
    difficulty_rating = Column(Float, default=0.0)  # 1-10 difficulty scale
    tags = Column(JSON, nullable=True)  # ["polite", "past-tense", "adjective"]
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    practice_sessions = relationship("JLPTPracticeSession", back_populates="grammar_item")


class JLPTKanji(Base):
    """JLPT Kanji characters with learning data"""
    __tablename__ = "jlpt_kanji"
    
    id = Column(Integer, primary_key=True, index=True)
    level = Column(Enum(JLPTLevel), nullable=False, index=True)
    
    # Kanji character
    character = Column(String(1), nullable=False, unique=True, index=True)
    stroke_count = Column(Integer, nullable=False)
    
    # Readings
    onyomi = Column(JSON, nullable=True)  # ["オン", "ヨミ"] - Chinese readings
    kunyomi = Column(JSON, nullable=True)  # ["くん", "よみ"] - Japanese readings
    
    # Meanings
    meanings = Column(JSON, nullable=False)  # ["meaning1", "meaning2"]
    
    # Learning aids
    mnemonics = Column(Text, nullable=True)  # Memory aids
    stroke_order = Column(JSON, nullable=True)  # Stroke order data
    radical = Column(String(50), nullable=True)  # Main radical
    components = Column(JSON, nullable=True)  # Kanji components
    
    # Usage examples
    vocabulary_examples = Column(JSON, nullable=False)  # [{"word": "単語", "reading": "たんご", "meaning": "word"}]
    sentence_examples = Column(JSON, nullable=False)  # Example sentences
    
    # Practice data
    common_combinations = Column(JSON, nullable=True)  # Common kanji combinations
    look_alikes = Column(JSON, nullable=True)  # Similar looking kanji
    
    # Difficulty and frequency
    frequency_rank = Column(Integer, nullable=True)  # Frequency in Japanese text
    difficulty_score = Column(Float, default=0.0)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())


class JLPTListening(Base):
    """JLPT Listening practice materials"""
    __tablename__ = "jlpt_listening"
    
    id = Column(Integer, primary_key=True, index=True)
    level = Column(Enum(JLPTLevel), nullable=False, index=True)
    
    # Audio content
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    audio_file_path = Column(String(500), nullable=False)
    duration_seconds = Column(Float, nullable=False)
    
    # Transcript and content
    transcript = Column(Text, nullable=False)  # Japanese transcript
    translation = Column(Text, nullable=False)  # English translation
    
    # Practice elements
    key_vocabulary = Column(JSON, nullable=False)  # Important words in audio
    grammar_points = Column(JSON, nullable=False)  # Grammar patterns used
    cultural_notes = Column(JSON, nullable=True)  # Cultural context
    
    # Questions
    comprehension_questions = Column(JSON, nullable=False)  # Multiple choice questions
    fill_in_blanks = Column(JSON, nullable=True)  # Fill in the blank exercises
    
    # Classification
    topic = Column(String(100), nullable=False)  # "daily_life", "business", "academic"
    scenario = Column(String(100), nullable=False)  # "conversation", "announcement", "lecture"
    speaker_count = Column(Integer, default=1)
    speaking_speed = Column(String(20), default="normal")  # "slow", "normal", "fast"
    
    # Difficulty
    difficulty_level = Column(Enum(DifficultyLevel), default=DifficultyLevel.INTERMEDIATE)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())


class JLPTVocabulary(Base):
    """JLPT Vocabulary words"""
    __tablename__ = "jlpt_vocabulary"
    
    id = Column(Integer, primary_key=True, index=True)
    level = Column(Enum(JLPTLevel), nullable=False, index=True)
    
    # Word data
    word = Column(String(100), nullable=False, index=True)
    reading = Column(String(100), nullable=False)  # Hiragana/katakana reading
    part_of_speech = Column(String(50), nullable=False)  # noun, verb, adjective, etc.
    
    # Meanings and usage
    meanings = Column(JSON, nullable=False)  # Multiple English meanings
    usage_notes = Column(Text, nullable=True)  # How to use the word
    formality = Column(String(20), default="neutral")  # casual, neutral, formal, keigo
    
    # Examples
    example_sentences = Column(JSON, nullable=False)  # Usage examples
    collocations = Column(JSON, nullable=True)  # Common word combinations
    
    # Learning aids
    mnemonics = Column(Text, nullable=True)
    synonyms = Column(JSON, nullable=True)
    antonyms = Column(JSON, nullable=True)
    related_words = Column(JSON, nullable=True)
    
    # Classification
    category = Column(String(100), nullable=True)  # "family", "business", "food", etc.
    frequency_rank = Column(Integer, nullable=True)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())


class JLPTPracticeSession(Base):
    """User practice sessions and progress tracking"""
    __tablename__ = "jlpt_practice_sessions"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Session info
    level = Column(Enum(JLPTLevel), nullable=False)
    question_type = Column(Enum(QuestionType), nullable=False)
    session_name = Column(String(200), nullable=True)
    
    # Content references
    grammar_item_id = Column(Integer, ForeignKey("jlpt_grammar.id"), nullable=True)
    kanji_id = Column(Integer, ForeignKey("jlpt_kanji.id"), nullable=True)
    listening_id = Column(Integer, ForeignKey("jlpt_listening.id"), nullable=True)
    vocabulary_id = Column(Integer, ForeignKey("jlpt_vocabulary.id"), nullable=True)
    
    # Performance
    total_questions = Column(Integer, nullable=False)
    correct_answers = Column(Integer, nullable=False)
    time_spent_seconds = Column(Integer, nullable=False)
    completion_percentage = Column(Float, nullable=False)
    
    # Detailed results
    question_results = Column(JSON, nullable=False)  # Individual question performance
    weak_areas = Column(JSON, nullable=True)  # Areas needing improvement
    
    # Session metadata
    started_at = Column(DateTime(timezone=True), server_default=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)
    
    # Relationships
    user = relationship("User", back_populates="jlpt_sessions")
    grammar_item = relationship("JLPTGrammar", back_populates="practice_sessions")


class JLPTProgress(Base):
    """User overall JLPT progress tracking"""
    __tablename__ = "jlpt_progress"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Target and current level
    target_level = Column(Enum(JLPTLevel), nullable=False)
    current_estimated_level = Column(Enum(JLPTLevel), nullable=True)
    
    # Progress by category
    grammar_progress = Column(JSON, nullable=False)  # Progress per level and topic
    kanji_progress = Column(JSON, nullable=False)
    listening_progress = Column(JSON, nullable=False)
    vocabulary_progress = Column(JSON, nullable=False)
    
    # Study statistics
    total_study_time_hours = Column(Float, default=0.0)
    study_streak_days = Column(Integer, default=0)
    last_study_date = Column(DateTime(timezone=True), nullable=True)
    
    # Performance metrics
    average_accuracy = Column(Float, default=0.0)
    improvement_rate = Column(Float, default=0.0)
    weak_areas = Column(JSON, nullable=True)
    strong_areas = Column(JSON, nullable=True)
    
    # Study preferences
    preferred_study_time = Column(Integer, nullable=True)  # Minutes per day
    notification_enabled = Column(Boolean, default=True)
    preferred_difficulty = Column(Enum(DifficultyLevel), default=DifficultyLevel.INTERMEDIATE)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="jlpt_progress")


class JLPTQuiz(Base):
    """Customizable JLPT quizzes and tests"""
    __tablename__ = "jlpt_quizzes"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Quiz metadata
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    level = Column(Enum(JLPTLevel), nullable=False)
    question_types = Column(JSON, nullable=False)  # ["grammar", "kanji", "vocabulary"]
    
    # Quiz configuration
    total_questions = Column(Integer, nullable=False)
    time_limit_minutes = Column(Integer, nullable=True)
    difficulty = Column(Enum(DifficultyLevel), default=DifficultyLevel.INTERMEDIATE)
    
    # Content selection criteria
    topic_filters = Column(JSON, nullable=True)  # Filter by topics
    include_audio = Column(Boolean, default=False)
    randomize_questions = Column(Boolean, default=True)
    
    # Quiz questions (dynamically generated or pre-defined)
    questions = Column(JSON, nullable=False)  # Quiz question data
    
    # Usage stats
    times_taken = Column(Integer, default=0)
    average_score = Column(Float, default=0.0)
    
    # Creator and visibility
    created_by = Column(String(100), default="system")
    is_public = Column(Boolean, default=True)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now()) 