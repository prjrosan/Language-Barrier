#!/usr/bin/env python3
"""
Database initialization script for Language Barrier
Populates the database with sample phrases and test data
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

from sqlalchemy.orm import Session
from app.models.database import SessionLocal, create_tables
from app.models.models import PhraseBank, User
from app.data.sample_phrases import SAMPLE_PHRASES
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def create_sample_user():
    """Create a sample user for testing"""
    db = SessionLocal()
    try:
        # Check if user already exists
        existing_user = db.query(User).filter(User.username == "test_user").first()
        if existing_user:
            logger.info("Test user already exists")
            return existing_user.id
        
        # Create test user
        user = User(
            username="test_user",
            email="test@example.com",
            native_language="en",
            preferred_target_language="ja"
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        
        logger.info(f"Created test user with ID: {user.id}")
        return user.id
        
    except Exception as e:
        logger.error(f"Failed to create test user: {e}")
        db.rollback()
        raise
    finally:
        db.close()


def populate_phrase_bank():
    """Populate the phrase bank with sample phrases"""
    db = SessionLocal()
    try:
        # Check if phrases already exist
        existing_count = db.query(PhraseBank).count()
        if existing_count > 0:
            logger.info(f"Phrase bank already has {existing_count} phrases")
            return
        
        # Add sample phrases
        for phrase_data in SAMPLE_PHRASES:
            phrase = PhraseBank(**phrase_data)
            db.add(phrase)
        
        db.commit()
        logger.info(f"Added {len(SAMPLE_PHRASES)} phrases to the phrase bank")
        
    except Exception as e:
        logger.error(f"Failed to populate phrase bank: {e}")
        db.rollback()
        raise
    finally:
        db.close()


def main():
    """Initialize the database with sample data"""
    try:
        logger.info("Starting database initialization...")
        
        # Create tables
        logger.info("Creating database tables...")
        create_tables()
        
        # Create sample user
        logger.info("Creating sample user...")
        user_id = create_sample_user()
        
        # Populate phrase bank
        logger.info("Populating phrase bank...")
        populate_phrase_bank()
        
        logger.info("Database initialization completed successfully!")
        logger.info(f"Test user ID: {user_id}")
        logger.info("You can now start the API server with: python -m app.main")
        
    except Exception as e:
        logger.error(f"Database initialization failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main() 