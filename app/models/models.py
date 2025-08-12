from sqlalchemy import Column, Integer, String, Text, DateTime, Float, Boolean, ForeignKey, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.models.database import Base
from datetime import datetime
from typing import Optional, Dict, Any


class User(Base):
    """User model for managing user accounts"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    native_language = Column(String(10), default="en")  # ISO language code
    preferred_target_language = Column(String(10), default="ja")
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    translations = relationship("Translation", back_populates="user")
    phrases = relationship("CustomPhrase", back_populates="user")
    conversations = relationship("Conversation", back_populates="user")
    jlpt_sessions = relationship("JLPTPracticeSession", back_populates="user")
    jlpt_progress = relationship("JLPTProgress", back_populates="user")


class Conversation(Base):
    """Conversation model to group related translations"""
    __tablename__ = "conversations"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    title = Column(String(255), nullable=True)
    context = Column(String(100), nullable=True)  # shopping, hospital, office, etc.
    location = Column(String(255), nullable=True)
    started_at = Column(DateTime(timezone=True), server_default=func.now())
    ended_at = Column(DateTime(timezone=True), nullable=True)
    is_active = Column(Boolean, default=True)
    
    # Relationships
    user = relationship("User", back_populates="conversations")
    translations = relationship("Translation", back_populates="conversation")


class Translation(Base):
    """Translation model to store individual translation requests"""
    __tablename__ = "translations"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    conversation_id = Column(Integer, ForeignKey("conversations.id"), nullable=True)
    
    # Original content
    original_text = Column(Text, nullable=False)
    source_language = Column(String(10), nullable=False)  # ISO language code
    
    # Translated content
    translated_text = Column(Text, nullable=False)
    target_language = Column(String(10), nullable=False)
    
    # Audio information
    audio_file_path = Column(String(500), nullable=True)
    audio_duration = Column(Float, nullable=True)  # Duration in seconds
    
    # AI confidence and metadata
    confidence_score = Column(Float, nullable=True)  # 0.0 to 1.0
    processing_time = Column(Float, nullable=True)  # Processing time in seconds
    
    # Context and cultural information
    detected_context = Column(String(100), nullable=True)
    cultural_tip = Column(Text, nullable=True)
    cultural_tip_category = Column(String(50), nullable=True)
    
    # Additional data
    additional_data = Column(JSON, nullable=True)  # Additional data like speaker info, noise level, etc.
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    user = relationship("User", back_populates="translations")
    conversation = relationship("Conversation", back_populates="translations")


class PhraseBank(Base):
    """Pre-loaded common phrases for different situations"""
    __tablename__ = "phrase_bank"
    
    id = Column(Integer, primary_key=True, index=True)
    category = Column(String(100), nullable=False, index=True)  # shopping, medical, etc.
    situation = Column(String(200), nullable=False)  # specific situation
    
    # Japanese phrase
    japanese_text = Column(Text, nullable=False)
    japanese_romaji = Column(Text, nullable=True)  # Romanized Japanese
    japanese_audio_path = Column(String(500), nullable=True)
    
    # English translation
    english_text = Column(Text, nullable=False)
    english_audio_path = Column(String(500), nullable=True)
    
    # Additional languages
    other_translations = Column(JSON, nullable=True)  # {"nepali": "...", "vietnamese": "..."}
    
    # Usage and popularity
    usage_count = Column(Integer, default=0)
    priority = Column(Integer, default=0)  # Higher number = higher priority
    
    # Cultural context
    cultural_context = Column(Text, nullable=True)
    politeness_level = Column(String(20), nullable=True)  # casual, polite, formal, keigo
    
    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())


class CustomPhrase(Base):
    """User's custom phrases and vocabulary"""
    __tablename__ = "custom_phrases"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Phrase content
    original_text = Column(Text, nullable=False)
    translated_text = Column(Text, nullable=False)
    source_language = Column(String(10), nullable=False)
    target_language = Column(String(10), nullable=False)
    
    # User's notes and tags
    notes = Column(Text, nullable=True)
    tags = Column(JSON, nullable=True)  # ["work", "urgent", "polite"]
    category = Column(String(100), nullable=True)
    
    # Usage tracking
    usage_count = Column(Integer, default=0)
    last_used = Column(DateTime(timezone=True), nullable=True)
    
    # Practice tracking
    practice_count = Column(Integer, default=0)
    mastery_level = Column(Integer, default=0)  # 0-5 scale
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="phrases")


class SystemMetrics(Base):
    """System performance and usage metrics"""
    __tablename__ = "system_metrics"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Performance metrics
    endpoint = Column(String(100), nullable=False)
    response_time = Column(Float, nullable=False)  # Response time in seconds
    success = Column(Boolean, nullable=False)
    error_message = Column(Text, nullable=True)
    
    # Usage metrics
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    source_language = Column(String(10), nullable=True)
    target_language = Column(String(10), nullable=True)
    
    # System resources
    cpu_usage = Column(Float, nullable=True)
    memory_usage = Column(Float, nullable=True)
    
    # Timestamp
    timestamp = Column(DateTime(timezone=True), server_default=func.now())


class AudioFile(Base):
    """Audio file metadata and storage information"""
    __tablename__ = "audio_files"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    
    # File information
    filename = Column(String(255), nullable=False)
    file_path = Column(String(500), nullable=False)
    file_size = Column(Integer, nullable=False)  # Size in bytes
    mime_type = Column(String(100), nullable=False)
    
    # Audio properties
    duration = Column(Float, nullable=True)  # Duration in seconds
    sample_rate = Column(Integer, nullable=True)
    channels = Column(Integer, nullable=True)
    bitrate = Column(Integer, nullable=True)
    
    # Processing status
    processing_status = Column(String(50), default="pending")  # pending, processing, completed, failed
    transcription_result = Column(Text, nullable=True)
    
    # Timestamps
    uploaded_at = Column(DateTime(timezone=True), server_default=func.now())
    processed_at = Column(DateTime(timezone=True), nullable=True) 