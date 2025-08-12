#!/usr/bin/env python3
"""
Test script for Language Barrier system
Tests the translation functionality without requiring audio files
"""

import sys
import os
import asyncio
sys.path.append(os.path.dirname(__file__))

from app.services.translation import translation_service
from app.core.config import settings
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def test_translation():
    """Test the translation service"""
    test_phrases = [
        "これはいくらですか？",  # How much is this?
        "すみません、駅はどこですか？",  # Excuse me, where is the station?
        "お水をください。",  # Water, please.
        "具合が悪いです。",  # I feel sick.
        "ありがとうございます。"  # Thank you very much.
    ]
    
    logger.info("Testing translation service...")
    
    for i, phrase in enumerate(test_phrases, 1):
        try:
            logger.info(f"\n--- Test {i} ---")
            logger.info(f"Original (Japanese): {phrase}")
            
            result = await translation_service.translate_text(
                text=phrase,
                source_language="ja",
                target_language="en",
                include_cultural_tips=True
            )
            
            logger.info(f"Translation: {result.get('translated_text')}")
            logger.info(f"Confidence: {result.get('confidence', 'N/A')}")
            logger.info(f"Context: {result.get('detected_context', 'None')}")
            
            if result.get('cultural_tip'):
                logger.info(f"Cultural Tip: {result.get('cultural_tip')}")
            
        except Exception as e:
            logger.error(f"Translation failed for phrase {i}: {e}")


async def test_context_detection():
    """Test context detection functionality"""
    test_contexts = [
        ("店でお金を払います", "shopping"),
        ("病院で薬をもらいます", "medical"),
        ("レストランで食べ物を注文します", "restaurant"),
        ("電車に乗ります", "transportation"),
        ("助けてください", "emergency")
    ]
    
    logger.info("\n" + "="*50)
    logger.info("Testing context detection...")
    
    for phrase, expected_context in test_contexts:
        try:
            detected = translation_service._detect_context(phrase)
            status = "✓" if detected == expected_context else "✗"
            logger.info(f"{status} '{phrase}' -> Detected: {detected}, Expected: {expected_context}")
        except Exception as e:
            logger.error(f"Context detection failed: {e}")


def test_configuration():
    """Test system configuration"""
    logger.info("\n" + "="*50)
    logger.info("Testing system configuration...")
    
    logger.info(f"Project: {settings.PROJECT_NAME}")
    logger.info(f"Version: {settings.VERSION}")
    logger.info(f"Debug mode: {settings.DEBUG}")
    logger.info(f"OpenAI API key configured: {'Yes' if settings.OPENAI_API_KEY else 'No'}")
    logger.info(f"Database URL: {settings.DATABASE_URL[:50]}...")
    logger.info(f"Upload directory: {settings.UPLOAD_DIR}")
    logger.info(f"Logs directory: {settings.LOGS_DIR}")


async def main():
    """Run all tests"""
    try:
        logger.info("="*60)
        logger.info("LANGUAGE BARRIER SYSTEM TEST")
        logger.info("="*60)
        
        # Test configuration
        test_configuration()
        
        # Test context detection
        await test_context_detection()
        
        # Test translation (requires OpenAI API key)
        if settings.OPENAI_API_KEY:
            await test_translation()
        else:
            logger.warning("\nSkipping translation tests - OpenAI API key not configured")
            logger.info("To test translations, set OPENAI_API_KEY in your .env file")
        
        logger.info("\n" + "="*60)
        logger.info("TEST COMPLETED")
        logger.info("="*60)
        
    except Exception as e:
        logger.error(f"Test failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main()) 