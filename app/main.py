from fastapi import FastAPI, HTTPException, Depends, UploadFile, File, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, HTMLResponse
from sqlalchemy.orm import Session
import logging
import time
import json
from typing import Optional, List
import os

from app.core.config import settings
from app.models.database import get_db, create_tables
from app.models.models import Translation, User, Conversation, PhraseBank
from app.models.jlpt_models import JLPTGrammar, JLPTKanji, JLPTLevel, QuestionType, DifficultyLevel
from app.services.speech_recognition import speech_service
from app.services.translation import translation_service
from app.services.jlpt_service import jlpt_service

# Configure logging
logging.basicConfig(
    level=getattr(logging, settings.LOG_LEVEL),
    format=settings.LOG_FORMAT
)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    debug=settings.DEBUG
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create database tables on startup
@app.on_event("startup")
async def startup_event():
    try:
        create_tables()
        logger.info("Application startup completed")
    except Exception as e:
        logger.error(f"Startup failed: {e}")
        raise

# WebSocket connection manager for real-time translation
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
        logger.info(f"New WebSocket connection. Total: {len(self.active_connections)}")

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
        logger.info(f"WebSocket disconnected. Total: {len(self.active_connections)}")

    async def send_personal_message(self, message: dict, websocket: WebSocket):
        await websocket.send_text(json.dumps(message))

    async def broadcast(self, message: dict):
        for connection in self.active_connections:
            try:
                await connection.send_text(json.dumps(message))
            except:
                self.disconnect(connection)

manager = ConnectionManager()

# Root endpoint
@app.get("/")
async def root():
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Language Barrier - Japanese Learning Platform</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                color: #333;
            }
            
            .container {
                max-width: 1200px;
                margin: 0 auto;
                padding: 20px;
            }
            
            .hero {
                text-align: center;
                padding: 80px 20px;
                color: white;
            }
            
            .hero h1 {
                font-size: 3.5rem;
                margin-bottom: 20px;
                text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
                background: linear-gradient(45deg, #fff, #f0f0f0);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                background-clip: text;
            }
            
            .hero p {
                font-size: 1.3rem;
                margin-bottom: 30px;
                opacity: 0.9;
                max-width: 600px;
                margin-left: auto;
                margin-right: auto;
            }
            
            .cta-buttons {
                display: flex;
                gap: 20px;
                justify-content: center;
                flex-wrap: wrap;
            }
            
            .btn {
                padding: 15px 30px;
                border: none;
                border-radius: 50px;
                font-size: 1.1rem;
                font-weight: 600;
                cursor: pointer;
                transition: all 0.3s ease;
                text-decoration: none;
                display: inline-block;
            }
            
            .btn-primary {
                background: linear-gradient(45deg, #ff6b6b, #ee5a24);
                color: white;
                box-shadow: 0 4px 15px rgba(255, 107, 107, 0.4);
            }
            
            .btn-primary:hover {
                transform: translateY(-2px);
                box-shadow: 0 6px 20px rgba(255, 107, 107, 0.6);
            }
            
            .btn-secondary {
                background: rgba(255, 255, 255, 0.2);
                color: white;
                border: 2px solid rgba(255, 255, 255, 0.3);
                backdrop-filter: blur(10px);
            }
            
            .btn-secondary:hover {
                background: rgba(255, 255, 255, 0.3);
                border-color: rgba(255, 255, 255, 0.5);
            }
            
            .features {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
                gap: 30px;
                margin-top: 80px;
            }
            
            .feature-card {
                background: rgba(255, 255, 255, 0.95);
                padding: 40px 30px;
                border-radius: 20px;
                text-align: center;
                box-shadow: 0 10px 30px rgba(0,0,0,0.1);
                transition: transform 0.3s ease;
                backdrop-filter: blur(10px);
            }
            
            .feature-card:hover {
                transform: translateY(-5px);
            }
            
            .feature-icon {
                font-size: 3rem;
                margin-bottom: 20px;
                color: #667eea;
            }
            
            .feature-card h3 {
                font-size: 1.5rem;
                margin-bottom: 15px;
                color: #333;
            }
            
            .feature-card p {
                color: #666;
                line-height: 1.6;
            }
            
            .stats {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 30px;
                margin-top: 80px;
                text-align: center;
            }
            
            .stat-item {
                color: white;
            }
            
            .stat-number {
                font-size: 2.5rem;
                font-weight: bold;
                margin-bottom: 10px;
                text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
            }
            
            .stat-label {
                font-size: 1.1rem;
                opacity: 0.9;
            }
            
            .footer {
                text-align: center;
                margin-top: 80px;
                padding: 40px 20px;
                color: rgba(255, 255, 255, 0.8);
                border-top: 1px solid rgba(255, 255, 255, 0.2);
            }
            
            .api-info {
                background: rgba(255, 255, 255, 0.1);
                padding: 20px;
                border-radius: 15px;
                margin-top: 40px;
                backdrop-filter: blur(10px);
            }
            
            .api-info h3 {
                margin-bottom: 15px;
                color: white;
            }
            
            .api-links {
                display: flex;
                gap: 15px;
                justify-content: center;
                flex-wrap: wrap;
            }
            
            .api-link {
                color: #ffd700;
                text-decoration: none;
                padding: 8px 16px;
                border-radius: 20px;
                background: rgba(255, 255, 255, 0.1);
                transition: all 0.3s ease;
            }
            
            .api-link:hover {
                background: rgba(255, 255, 255, 0.2);
                color: #fff;
            }
            
            @media (max-width: 768px) {
                .hero h1 {
                    font-size: 2.5rem;
                }
                
                .hero p {
                    font-size: 1.1rem;
                }
                
                .cta-buttons {
                    flex-direction: column;
                    align-items: center;
                }
                
                .btn {
                    width: 100%;
                    max-width: 300px;
                }
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="hero">
                <h1>🌏 Language Barrier</h1>
                <p>Your gateway to mastering Japanese through AI-powered translation, JLPT practice, and real-time learning tools.</p>
                <div class="cta-buttons">
                    <a href="/docs" class="btn btn-primary">🚀 Explore API</a>
                    <a href="#features" class="btn btn-secondary">✨ Learn More</a>
                </div>
            </div>
            
            <div class="features" id="features">
                <div class="feature-card">
                    <div class="feature-icon">🎯</div>
                    <h3>JLPT Practice</h3>
                    <p>Comprehensive practice tests for all JLPT levels with grammar, kanji, and vocabulary exercises.</p>
                </div>
                
                <div class="feature-card">
                    <div class="feature-icon">🔊</div>
                    <h3>Audio Transcription</h3>
                    <p>Convert Japanese speech to text using advanced AI technology for improved listening skills.</p>
                </div>
                
                <div class="feature-card">
                    <div class="feature-icon">🌍</div>
                    <h3>Smart Translation</h3>
                    <p>Context-aware translations with cultural tips to help you understand Japanese beyond words.</p>
                </div>
                
                <div class="feature-card">
                    <div class="feature-icon">📊</div>
                    <h3>Progress Tracking</h3>
                    <p>Monitor your learning journey with detailed analytics and personalized study plans.</p>
                </div>
                
                <div class="feature-card">
                    <div class="feature-icon">💬</div>
                    <h3>Real-time Chat</h3>
                    <p>Practice Japanese conversation with WebSocket-powered real-time translation support.</p>
                </div>
                
                <div class="feature-card">
                    <div class="feature-icon">📚</div>
                    <h3>Phrase Bank</h3>
                    <p>Access a curated collection of essential Japanese phrases for everyday situations.</p>
                </div>
            </div>
            
            <div class="stats">
                <div class="stat-item">
                    <div class="stat-number">5</div>
                    <div class="stat-label">JLPT Levels</div>
                </div>
                <div class="stat-item">
                    <div class="stat-number">1000+</div>
                    <div class="stat-label">Practice Questions</div>
                </div>
                <div class="stat-item">
                    <div class="stat-number">50+</div>
                    <div class="stat-label">Languages</div>
                </div>
                <div class="stat-item">
                    <div class="stat-number">24/7</div>
                    <div class="stat-label">Available</div>
                </div>
            </div>
            
            <div class="api-info">
                <h3>🔧 Developer Resources</h3>
                <div class="api-links">
                    <a href="/docs" class="api-link">📖 API Documentation</a>
                    <a href="/health" class="api-link">💚 Health Check</a>
                    <a href="/openapi.json" class="api-link">📋 OpenAPI Spec</a>
                </div>
            </div>
            
            <div class="footer">
                <p><strong>Language Barrier v1.0.0</strong> - Built with ❤️ by Praja Rosan</p>
                <p>Empowering students worldwide to break down language barriers</p>
            </div>
        </div>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)

# Health check
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": time.time(),
        "version": settings.VERSION
    }

# Audio upload and transcription
@app.post("/api/v1/transcribe")
async def transcribe_audio(
    file: UploadFile = File(...),
    language: str = "ja",
    db: Session = Depends(get_db)
):
    """Transcribe uploaded audio file"""
    start_time = time.time()
    
    try:
        # Validate file
        if not file.filename.endswith(tuple(settings.ALLOWED_AUDIO_EXTENSIONS)):
            raise HTTPException(
                status_code=400,
                detail=f"Invalid file type. Allowed: {settings.ALLOWED_AUDIO_EXTENSIONS}"
            )
        
        # Save uploaded file
        upload_path = settings.UPLOAD_DIR / file.filename
        with open(upload_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
        
        # Transcribe audio
        transcription_result = await speech_service.transcribe_audio(
            str(upload_path), language=language
        )
        
        # Clean up uploaded file
        os.unlink(upload_path)
        
        processing_time = time.time() - start_time
        
        return {
            "text": transcription_result["text"],
            "language": transcription_result["language"],
            "confidence": transcription_result["confidence"],
            "segments": transcription_result["segments"],
            "processing_time": processing_time,
            "processing_info": transcription_result["processing_info"]
        }
        
    except Exception as e:
        logger.error(f"Transcription failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# Translation endpoint
@app.post("/api/v1/translate")
async def translate_text(
    text: str,
    source_language: str = "ja",
    target_language: str = "en",
    include_cultural_tips: bool = True,
    user_id: Optional[int] = None,
    conversation_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """Translate text with cultural context"""
    start_time = time.time()
    
    try:
        # Perform translation
        translation_result = await translation_service.translate_text(
            text=text,
            source_language=source_language,
            target_language=target_language,
            include_cultural_tips=include_cultural_tips
        )
        
        processing_time = time.time() - start_time
        
        # Save to database if user_id provided
        if user_id:
            translation_record = Translation(
                user_id=user_id,
                conversation_id=conversation_id,
                original_text=text,
                source_language=source_language,
                translated_text=translation_result["translated_text"],
                target_language=target_language,
                confidence_score=translation_result.get("confidence"),
                processing_time=processing_time,
                detected_context=translation_result.get("detected_context"),
                cultural_tip=translation_result.get("cultural_tip"),
                cultural_tip_category=translation_result.get("cultural_tip_category")
            )
            db.add(translation_record)
            db.commit()
            db.refresh(translation_record)
            
            translation_result["id"] = translation_record.id
        
        translation_result["processing_time"] = processing_time
        
        return translation_result
        
    except Exception as e:
        logger.error(f"Translation failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# Combined transcribe and translate
@app.post("/api/v1/transcribe-translate")
async def transcribe_and_translate(
    file: UploadFile = File(...),
    source_language: str = "ja",
    target_language: str = "en",
    include_cultural_tips: bool = True,
    user_id: Optional[int] = None,
    conversation_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """Transcribe audio and translate in one step"""
    start_time = time.time()
    
    try:
        # Validate file
        if not file.filename.endswith(tuple(settings.ALLOWED_AUDIO_EXTENSIONS)):
            raise HTTPException(
                status_code=400,
                detail=f"Invalid file type. Allowed: {settings.ALLOWED_AUDIO_EXTENSIONS}"
            )
        
        # Save uploaded file
        upload_path = settings.UPLOAD_DIR / file.filename
        with open(upload_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
        
        # Transcribe audio
        transcription_result = await speech_service.transcribe_audio(
            str(upload_path), language=source_language
        )
        
        # Translate transcribed text
        translation_result = await translation_service.translate_text(
            text=transcription_result["text"],
            source_language=source_language,
            target_language=target_language,
            include_cultural_tips=include_cultural_tips
        )
        
        # Clean up uploaded file
        os.unlink(upload_path)
        
        processing_time = time.time() - start_time
        
        # Save to database if user_id provided
        if user_id:
            translation_record = Translation(
                user_id=user_id,
                conversation_id=conversation_id,
                original_text=transcription_result["text"],
                source_language=source_language,
                translated_text=translation_result["translated_text"],
                target_language=target_language,
                audio_file_path=file.filename,
                audio_duration=transcription_result.get("duration"),
                confidence_score=min(
                    transcription_result.get("confidence", 1.0),
                    translation_result.get("confidence", 1.0)
                ),
                processing_time=processing_time,
                detected_context=translation_result.get("detected_context"),
                cultural_tip=translation_result.get("cultural_tip"),
                cultural_tip_category=translation_result.get("cultural_tip_category")
            )
            db.add(translation_record)
            db.commit()
            db.refresh(translation_record)
        
        return {
            "transcription": {
                "text": transcription_result["text"],
                "language": transcription_result["language"],
                "confidence": transcription_result["confidence"],
                "segments": transcription_result["segments"]
            },
            "translation": translation_result,
            "processing_time": processing_time,
            "combined_confidence": min(
                transcription_result.get("confidence", 1.0),
                translation_result.get("confidence", 1.0)
            )
        }
        
    except Exception as e:
        logger.error(f"Transcribe and translate failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# Get translation history
@app.get("/api/v1/translations")
async def get_translations(
    user_id: Optional[int] = None,
    conversation_id: Optional[int] = None,
    limit: int = 50,
    offset: int = 0,
    db: Session = Depends(get_db)
):
    """Get translation history"""
    try:
        query = db.query(Translation)
        
        if user_id:
            query = query.filter(Translation.user_id == user_id)
        
        if conversation_id:
            query = query.filter(Translation.conversation_id == conversation_id)
        
        translations = query.order_by(Translation.created_at.desc()).offset(offset).limit(limit).all()
        
        return {
            "translations": [
                {
                    "id": t.id,
                    "original_text": t.original_text,
                    "translated_text": t.translated_text,
                    "source_language": t.source_language,
                    "target_language": t.target_language,
                    "confidence_score": t.confidence_score,
                    "detected_context": t.detected_context,
                    "cultural_tip": t.cultural_tip,
                    "created_at": t.created_at.isoformat()
                }
                for t in translations
            ],
            "total": query.count(),
            "offset": offset,
            "limit": limit
        }
        
    except Exception as e:
        logger.error(f"Failed to get translations: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# Get phrase bank
@app.get("/api/v1/phrases")
async def get_phrase_bank(
    category: Optional[str] = None,
    limit: int = 20,
    db: Session = Depends(get_db)
):
    """Get common phrases from phrase bank"""
    try:
        query = db.query(PhraseBank)
        
        if category:
            query = query.filter(PhraseBank.category == category)
        
        phrases = query.order_by(PhraseBank.priority.desc()).limit(limit).all()
        
        return {
            "phrases": [
                {
                    "id": p.id,
                    "category": p.category,
                    "situation": p.situation,
                    "japanese_text": p.japanese_text,
                    "japanese_romaji": p.japanese_romaji,
                    "english_text": p.english_text,
                    "cultural_context": p.cultural_context,
                    "politeness_level": p.politeness_level
                }
                for p in phrases
            ]
        }
        
    except Exception as e:
        logger.error(f"Failed to get phrases: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# JLPT Practice Endpoints

@app.get("/api/v1/jlpt/grammar/{level}")
async def get_jlpt_grammar(
    level: str,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """Get JLPT grammar patterns for a specific level"""
    try:
        jlpt_level = JLPTLevel(level.upper())
        grammar_items = await jlpt_service.get_grammar_by_level(jlpt_level, limit, db)
        
        return {
            "level": level.upper(),
            "total_items": len(grammar_items),
            "grammar_patterns": grammar_items
        }
        
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid JLPT level. Use N5, N4, N3, N2, or N1")
    except Exception as e:
        logger.error(f"JLPT grammar endpoint failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/v1/jlpt/kanji/{level}")
async def get_jlpt_kanji(
    level: str,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """Get JLPT kanji for a specific level"""
    try:
        jlpt_level = JLPTLevel(level.upper())
        kanji_items = await jlpt_service.get_kanji_by_level(jlpt_level, limit, db)
        
        return {
            "level": level.upper(),
            "total_items": len(kanji_items),
            "kanji_list": kanji_items
        }
        
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid JLPT level. Use N5, N4, N3, N2, or N1")
    except Exception as e:
        logger.error(f"JLPT kanji endpoint failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/v1/jlpt/quiz/grammar")
async def create_grammar_quiz(
    level: str,
    num_questions: int = 10,
    difficulty: str = "intermediate",
    db: Session = Depends(get_db)
):
    """Generate a JLPT grammar quiz"""
    try:
        jlpt_level = JLPTLevel(level.upper())
        difficulty_level = DifficultyLevel(difficulty.lower())
        
        quiz = await jlpt_service.generate_grammar_quiz(
            jlpt_level, num_questions, difficulty_level, db
        )
        
        return quiz
        
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        logger.error(f"Grammar quiz generation failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/v1/jlpt/quiz/kanji")
async def create_kanji_quiz(
    level: str,
    num_questions: int = 10,
    quiz_type: str = "reading",
    difficulty: str = "intermediate",
    db: Session = Depends(get_db)
):
    """Generate a JLPT kanji quiz"""
    try:
        jlpt_level = JLPTLevel(level.upper())
        difficulty_level = DifficultyLevel(difficulty.lower())
        
        if quiz_type not in ["reading", "meaning", "mixed"]:
            raise HTTPException(status_code=400, detail="quiz_type must be 'reading', 'meaning', or 'mixed'")
        
        quiz = await jlpt_service.generate_kanji_quiz(
            jlpt_level, num_questions, quiz_type, difficulty_level, db
        )
        
        return quiz
        
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        logger.error(f"Kanji quiz generation failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/v1/jlpt/quiz/grade")
async def grade_quiz(
    quiz_id: str,
    user_answers: list,
    user_id: Optional[int] = None,
    completion_time: int = 0,
    db: Session = Depends(get_db)
):
    """Grade a completed JLPT quiz"""
    try:
        # In a real implementation, you'd retrieve quiz_data from database/cache
        # For demo purposes, we'll create mock quiz data
        mock_quiz_data = {
            "quiz_id": quiz_id,
            "level": "N5",
            "type": "grammar",
            "questions": [
                {"id": 1, "correct_answer": 0, "explanation": "です is the polite form"},
                {"id": 2, "correct_answer": 1, "explanation": "て form is used for continuous actions"}
            ],
            "completion_time": completion_time
        }
        
        if not user_id:
            # Create anonymous grading
            correct_count = 0
            for i, question in enumerate(mock_quiz_data["questions"]):
                if i < len(user_answers) and user_answers[i] == question["correct_answer"]:
                    correct_count += 1
            
            score_percentage = (correct_count / len(mock_quiz_data["questions"])) * 100
            
            return {
                "score": {
                    "correct": correct_count,
                    "total": len(mock_quiz_data["questions"]),
                    "percentage": score_percentage
                },
                "message": "Quiz graded successfully (anonymous mode)"
            }
        
        # Grade with user tracking
        result = await jlpt_service.grade_quiz(user_id, mock_quiz_data, user_answers, db)
        return result
        
    except Exception as e:
        logger.error(f"Quiz grading failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/v1/jlpt/progress/{user_id}")
async def get_user_jlpt_progress(
    user_id: int,
    db: Session = Depends(get_db)
):
    """Get user's JLPT learning progress"""
    try:
        progress = await jlpt_service.get_user_progress(user_id, db)
        return progress
        
    except Exception as e:
        logger.error(f"Getting user progress failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/v1/jlpt/study-plan")
async def create_study_plan(
    user_id: int,
    target_level: str,
    daily_study_minutes: int = 30,
    db: Session = Depends(get_db)
):
    """Generate a personalized JLPT study plan"""
    try:
        jlpt_level = JLPTLevel(target_level.upper())
        
        study_plan = await jlpt_service.get_study_plan(
            user_id, jlpt_level, daily_study_minutes, db
        )
        
        return study_plan
        
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid JLPT level")
    except Exception as e:
        logger.error(f"Study plan generation failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# WebSocket endpoint for real-time translation
@app.websocket("/ws/translate")
async def websocket_translate_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            try:
                message = json.loads(data)
                
                if message["type"] == "audio_chunk":
                    # Handle real-time audio chunk
                    audio_data = message["audio_data"]  # Base64 encoded
                    language = message.get("language", "ja")
                    
                    # Decode audio data (you'd implement this based on your audio format)
                    # transcription = await speech_service.transcribe_audio_chunk(audio_data, language)
                    
                    # For now, echo back
                    await manager.send_personal_message({
                        "type": "transcription",
                        "text": "Real-time transcription would appear here",
                        "confidence": 0.9
                    }, websocket)
                
                elif message["type"] == "translate_text":
                    # Handle text translation
                    text = message["text"]
                    source_lang = message.get("source_language", "ja")
                    target_lang = message.get("target_language", "en")
                    
                    translation_result = await translation_service.translate_text(
                        text, source_lang, target_lang
                    )
                    
                    await manager.send_personal_message({
                        "type": "translation",
                        "original_text": text,
                        "translated_text": translation_result["translated_text"],
                        "confidence": translation_result.get("confidence"),
                        "cultural_tip": translation_result.get("cultural_tip"),
                        "detected_context": translation_result.get("detected_context")
                    }, websocket)
                
            except json.JSONDecodeError:
                await manager.send_personal_message({
                    "type": "error",
                    "message": "Invalid JSON format"
                }, websocket)
            except Exception as e:
                await manager.send_personal_message({
                    "type": "error",
                    "message": str(e)
                }, websocket)
                
    except WebSocketDisconnect:
        manager.disconnect(websocket)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    ) 