import tempfile
import os
from typing import Optional, Dict, Any
from pathlib import Path
import logging
from app.core.config import settings

logger = logging.getLogger(__name__)


class SpeechRecognitionService:
    """Service for converting audio to text using OpenAI Whisper"""
    
    def __init__(self):
        self.model = None
        self.model_name = "base"  # Options: tiny, base, small, medium, large
        self.device = "cpu"  # Default to CPU
        logger.warning("Speech recognition service initialized without Whisper model - audio transcription will not work")
    
    def _load_model(self):
        """Load the Whisper model - currently disabled"""
        logger.warning("Whisper model loading is disabled - install openai-whisper and torch to enable")
        pass
    
    async def transcribe_audio(
        self, 
        audio_file_path: str, 
        language: str = "ja",
        **kwargs
    ) -> Dict[str, Any]:
        """
        Transcribe audio file to text - currently disabled
        
        Args:
            audio_file_path: Path to the audio file
            language: Language code (e.g., 'ja' for Japanese)
            **kwargs: Additional arguments for Whisper
            
        Returns:
            Dictionary containing error message
        """
        logger.warning("Audio transcription is disabled - install openai-whisper and torch to enable")
        return {
            "text": "",
            "language": language,
            "segments": [],
            "confidence": 0.0,
            "error": "Audio transcription is disabled - install openai-whisper and torch to enable",
            "processing_info": {
                "model": "disabled",
                "device": "disabled",
                "language_detected": language
            }
        }
    
    async def transcribe_audio_chunk(
        self, 
        audio_data: bytes, 
        language: str = "ja"
    ) -> Dict[str, Any]:
        """
        Transcribe audio chunk from bytes - currently disabled
        
        Args:
            audio_data: Raw audio data as bytes
            language: Language code
            
        Returns:
            Dictionary containing error message
        """
        logger.warning("Audio chunk transcription is disabled - install openai-whisper and torch to enable")
        return {
            "text": "",
            "language": language,
            "segments": [],
            "confidence": 0.0,
            "error": "Audio chunk transcription is disabled - install openai-whisper and torch to enable"
        }
    
    def _calculate_average_confidence(self, segments: list) -> float:
        """Calculate average confidence from segments"""
        if not segments:
            return 0.0
        total_confidence = sum(segment.get("confidence", 0) for segment in segments)
        return total_confidence / len(segments)
    
    def get_supported_languages(self) -> list:
        """Get list of supported languages - currently limited"""
        return ["ja", "en"]  # Basic support for Japanese and English
    
    def change_model(self, model_name: str):
        """Change the Whisper model - currently disabled"""
        logger.warning(f"Model change to '{model_name}' is disabled - install openai-whisper and torch to enable")
        self.model_name = model_name


# Global instance
speech_service = SpeechRecognitionService() 