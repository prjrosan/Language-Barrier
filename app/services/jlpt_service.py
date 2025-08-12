"""
JLPT Practice Service
Comprehensive JLPT learning system for grammar, kanji, and listening
Created by Praja Rosan
"""

import random
import asyncio
from typing import Dict, List, Optional, Any
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_

from app.models.jlpt_models import (
    JLPTGrammar, JLPTKanji, JLPTListening, JLPTVocabulary,
    JLPTPracticeSession, JLPTProgress, JLPTQuiz,
    JLPTLevel, QuestionType, DifficultyLevel
)
from app.models.models import User
from app.data.jlpt.jlpt_grammar_data import JLPT_GRAMMAR_DATA
from app.data.jlpt.jlpt_kanji_data import JLPT_KANJI_DATA
import logging

logger = logging.getLogger(__name__)


class JLPTService:
    """Service for JLPT practice and learning"""
    
    def __init__(self):
        self.difficulty_multipliers = {
            DifficultyLevel.BEGINNER: 0.8,
            DifficultyLevel.INTERMEDIATE: 1.0,
            DifficultyLevel.ADVANCED: 1.2
        }
    
    async def get_grammar_by_level(
        self, 
        level: JLPTLevel, 
        limit: int = 10,
        db: Session = None
    ) -> List[Dict[str, Any]]:
        """Get grammar patterns for a specific JLPT level"""
        try:
            if db:
                # Get from database
                grammar_items = db.query(JLPTGrammar).filter(
                    JLPTGrammar.level == level
                ).order_by(JLPTGrammar.frequency_score.desc()).limit(limit).all()
                
                return [self._format_grammar_item(item) for item in grammar_items]
            else:
                # Get from static data
                level_str = level.value if hasattr(level, 'value') else str(level)
                grammar_data = JLPT_GRAMMAR_DATA.get(level_str, [])
                return grammar_data[:limit]
                
        except Exception as e:
            logger.error(f"Error getting grammar by level: {e}")
            return []
    
    async def get_kanji_by_level(
        self, 
        level: JLPTLevel, 
        limit: int = 10,
        db: Session = None
    ) -> List[Dict[str, Any]]:
        """Get kanji characters for a specific JLPT level"""
        try:
            if db:
                # Get from database
                kanji_items = db.query(JLPTKanji).filter(
                    JLPTKanji.level == level
                ).order_by(JLPTKanji.frequency_rank).limit(limit).all()
                
                return [self._format_kanji_item(item) for item in kanji_items]
            else:
                # Get from static data
                level_str = level.value if hasattr(level, 'value') else str(level)
                kanji_data = JLPT_KANJI_DATA.get(level_str, [])
                return kanji_data[:limit]
                
        except Exception as e:
            logger.error(f"Error getting kanji by level: {e}")
            return []
    
    async def generate_grammar_quiz(
        self,
        level: JLPTLevel,
        num_questions: int = 10,
        difficulty: DifficultyLevel = DifficultyLevel.INTERMEDIATE,
        db: Session = None
    ) -> Dict[str, Any]:
        """Generate a grammar quiz for the specified level"""
        try:
            grammar_items = await self.get_grammar_by_level(level, num_questions * 2, db)
            
            if not grammar_items:
                return {"error": "No grammar data available for this level"}
            
            # Select questions based on difficulty
            selected_items = self._select_by_difficulty(grammar_items, num_questions, difficulty)
            
            quiz_questions = []
            for item in selected_items:
                if "practice_questions" in item and item["practice_questions"]:
                    for practice_q in item["practice_questions"]:
                        quiz_questions.append({
                            "id": len(quiz_questions) + 1,
                            "type": "grammar",
                            "pattern": item["pattern"],
                            "question": practice_q["question"],
                            "options": practice_q["options"],
                            "correct_answer": practice_q["correct"],
                            "explanation": practice_q["explanation"],
                            "example_sentences": item["example_sentences"][:2],
                            "difficulty": self._calculate_question_difficulty(item, difficulty)
                        })
            
            # Shuffle and limit questions
            random.shuffle(quiz_questions)
            quiz_questions = quiz_questions[:num_questions]
            
            return {
                "quiz_id": f"grammar_{level.value}_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                "level": level.value,
                "type": "grammar",
                "total_questions": len(quiz_questions),
                "questions": quiz_questions,
                "time_limit_minutes": len(quiz_questions) * 2,  # 2 minutes per question
                "instructions": f"Choose the best option to complete each sentence. This is a {level.value} level grammar quiz."
            }
            
        except Exception as e:
            logger.error(f"Error generating grammar quiz: {e}")
            return {"error": str(e)}
    
    async def generate_kanji_quiz(
        self,
        level: JLPTLevel,
        num_questions: int = 10,
        quiz_type: str = "reading",  # "reading", "meaning", "mixed"
        difficulty: DifficultyLevel = DifficultyLevel.INTERMEDIATE,
        db: Session = None
    ) -> Dict[str, Any]:
        """Generate a kanji quiz (reading or meaning)"""
        try:
            kanji_items = await self.get_kanji_by_level(level, num_questions * 2, db)
            
            if not kanji_items:
                return {"error": "No kanji data available for this level"}
            
            selected_items = self._select_by_difficulty(kanji_items, num_questions, difficulty)
            
            quiz_questions = []
            for i, kanji in enumerate(selected_items):
                if quiz_type == "reading":
                    question = self._create_kanji_reading_question(kanji, i + 1)
                elif quiz_type == "meaning":
                    question = self._create_kanji_meaning_question(kanji, i + 1)
                else:  # mixed
                    question_type = "reading" if i % 2 == 0 else "meaning"
                    if question_type == "reading":
                        question = self._create_kanji_reading_question(kanji, i + 1)
                    else:
                        question = self._create_kanji_meaning_question(kanji, i + 1)
                
                quiz_questions.append(question)
            
            return {
                "quiz_id": f"kanji_{level.value}_{quiz_type}_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                "level": level.value,
                "type": "kanji",
                "subtype": quiz_type,
                "total_questions": len(quiz_questions),
                "questions": quiz_questions,
                "time_limit_minutes": len(quiz_questions) * 1.5,  # 1.5 minutes per question
                "instructions": f"Select the correct {quiz_type} for each kanji. This is a {level.value} level kanji quiz."
            }
            
        except Exception as e:
            logger.error(f"Error generating kanji quiz: {e}")
            return {"error": str(e)}
    
    async def grade_quiz(
        self,
        user_id: int,
        quiz_data: Dict[str, Any],
        user_answers: List[int],
        db: Session
    ) -> Dict[str, Any]:
        """Grade a completed quiz and update user progress"""
        try:
            questions = quiz_data["questions"]
            total_questions = len(questions)
            correct_count = 0
            question_results = []
            
            # Grade each question
            for i, question in enumerate(questions):
                user_answer = user_answers[i] if i < len(user_answers) else -1
                correct_answer = question["correct_answer"]
                is_correct = user_answer == correct_answer
                
                if is_correct:
                    correct_count += 1
                
                question_results.append({
                    "question_id": question["id"],
                    "user_answer": user_answer,
                    "correct_answer": correct_answer,
                    "is_correct": is_correct,
                    "explanation": question.get("explanation", "")
                })
            
            # Calculate score and performance
            score_percentage = (correct_count / total_questions) * 100
            completion_time = quiz_data.get("completion_time", 0)
            
            # Determine performance level
            if score_percentage >= 90:
                performance = "excellent"
            elif score_percentage >= 75:
                performance = "good"
            elif score_percentage >= 60:
                performance = "average"
            else:
                performance = "needs_improvement"
            
            # Save practice session
            session = JLPTPracticeSession(
                user_id=user_id,
                level=JLPTLevel(quiz_data["level"]),
                question_type=QuestionType(quiz_data["type"].upper()),
                session_name=f"{quiz_data['type']} Quiz - {quiz_data['level']}",
                total_questions=total_questions,
                correct_answers=correct_count,
                time_spent_seconds=completion_time,
                completion_percentage=score_percentage,
                question_results=question_results,
                completed_at=datetime.now()
            )
            
            db.add(session)
            db.commit()
            
            # Update user progress
            await self._update_user_progress(user_id, quiz_data, score_percentage, db)
            
            return {
                "session_id": session.id,
                "score": {
                    "correct": correct_count,
                    "total": total_questions,
                    "percentage": score_percentage,
                    "performance": performance
                },
                "question_results": question_results,
                "recommendations": self._generate_recommendations(question_results, quiz_data),
                "next_steps": self._suggest_next_steps(score_percentage, quiz_data["level"])
            }
            
        except Exception as e:
            logger.error(f"Error grading quiz: {e}")
            return {"error": str(e)}
    
    async def get_user_progress(
        self,
        user_id: int,
        db: Session
    ) -> Dict[str, Any]:
        """Get comprehensive user JLPT progress"""
        try:
            # Get user's JLPT progress record
            progress = db.query(JLPTProgress).filter(
                JLPTProgress.user_id == user_id
            ).first()
            
            if not progress:
                # Create initial progress record
                progress = JLPTProgress(
                    user_id=user_id,
                    target_level=JLPTLevel.N5,
                    grammar_progress={},
                    kanji_progress={},
                    listening_progress={},
                    vocabulary_progress={}
                )
                db.add(progress)
                db.commit()
                db.refresh(progress)
            
            # Get recent practice sessions
            recent_sessions = db.query(JLPTPracticeSession).filter(
                JLPTPracticeSession.user_id == user_id
            ).order_by(JLPTPracticeSession.completed_at.desc()).limit(10).all()
            
            # Calculate statistics
            stats = self._calculate_user_stats(recent_sessions)
            
            return {
                "user_id": user_id,
                "target_level": progress.target_level.value,
                "current_estimated_level": progress.current_estimated_level.value if progress.current_estimated_level else None,
                "overall_progress": {
                    "grammar": progress.grammar_progress,
                    "kanji": progress.kanji_progress,
                    "listening": progress.listening_progress,
                    "vocabulary": progress.vocabulary_progress
                },
                "study_stats": {
                    "total_study_time_hours": progress.total_study_time_hours,
                    "study_streak_days": progress.study_streak_days,
                    "last_study_date": progress.last_study_date.isoformat() if progress.last_study_date else None,
                    "average_accuracy": progress.average_accuracy,
                    "sessions_completed": len(recent_sessions)
                },
                "recent_performance": stats,
                "weak_areas": progress.weak_areas or [],
                "strong_areas": progress.strong_areas or [],
                "recommendations": self._generate_study_recommendations(progress, stats)
            }
            
        except Exception as e:
            logger.error(f"Error getting user progress: {e}")
            return {"error": str(e)}
    
    async def get_study_plan(
        self,
        user_id: int,
        target_level: JLPTLevel,
        study_time_per_day: int = 30,  # minutes
        db: Session = None
    ) -> Dict[str, Any]:
        """Generate a personalized study plan"""
        try:
            progress = await self.get_user_progress(user_id, db) if db else {}
            
            # Calculate study distribution
            total_weekly_time = study_time_per_day * 7
            
            study_distribution = {
                "grammar": int(total_weekly_time * 0.35),  # 35%
                "kanji": int(total_weekly_time * 0.30),    # 30%
                "vocabulary": int(total_weekly_time * 0.20), # 20%
                "listening": int(total_weekly_time * 0.15)   # 15%
            }
            
            # Generate weekly schedule
            weekly_schedule = self._generate_weekly_schedule(
                target_level, 
                study_time_per_day, 
                study_distribution
            )
            
            return {
                "user_id": user_id,
                "target_level": target_level.value,
                "daily_study_time_minutes": study_time_per_day,
                "weekly_schedule": weekly_schedule,
                "study_distribution": study_distribution,
                "milestones": self._generate_milestones(target_level),
                "estimated_completion_weeks": self._estimate_completion_time(target_level, study_time_per_day),
                "tips": [
                    "Study a little bit every day rather than cramming",
                    "Review previous lessons regularly",
                    "Practice with real Japanese content (anime, news, etc.)",
                    "Don't just memorize - understand the patterns",
                    "Use spaced repetition for vocabulary and kanji"
                ]
            }
            
        except Exception as e:
            logger.error(f"Error generating study plan: {e}")
            return {"error": str(e)}
    
    def _format_grammar_item(self, item: JLPTGrammar) -> Dict[str, Any]:
        """Format grammar item for API response"""
        return {
            "id": item.id,
            "pattern": item.pattern,
            "structure": item.structure,
            "meaning": item.meaning,
            "usage": item.usage,
            "example_sentences": item.example_sentences,
            "practice_questions": item.practice_questions,
            "frequency_score": item.frequency_score,
            "difficulty_rating": item.difficulty_rating,
            "tags": item.tags
        }
    
    def _format_kanji_item(self, item: JLPTKanji) -> Dict[str, Any]:
        """Format kanji item for API response"""
        return {
            "id": item.id,
            "character": item.character,
            "stroke_count": item.stroke_count,
            "onyomi": item.onyomi,
            "kunyomi": item.kunyomi,
            "meanings": item.meanings,
            "mnemonics": item.mnemonics,
            "vocabulary_examples": item.vocabulary_examples,
            "sentence_examples": item.sentence_examples,
            "frequency_rank": item.frequency_rank,
            "difficulty_score": item.difficulty_score
        }
    
    def _select_by_difficulty(
        self, 
        items: List[Dict], 
        count: int, 
        difficulty: DifficultyLevel
    ) -> List[Dict]:
        """Select items based on difficulty level"""
        multiplier = self.difficulty_multipliers[difficulty]
        
        # Sort by difficulty score
        sorted_items = sorted(items, key=lambda x: x.get("difficulty_rating", 5.0))
        
        if difficulty == DifficultyLevel.BEGINNER:
            # Take easier items
            return sorted_items[:count]
        elif difficulty == DifficultyLevel.ADVANCED:
            # Take harder items
            return sorted_items[-count:]
        else:
            # Take mixed difficulty
            return sorted_items[len(sorted_items)//4:len(sorted_items)*3//4][:count]
    
    def _create_kanji_reading_question(self, kanji: Dict, question_id: int) -> Dict[str, Any]:
        """Create a kanji reading question"""
        correct_readings = kanji.get("onyomi", []) + kanji.get("kunyomi", [])
        correct_answer = random.choice(correct_readings) if correct_readings else "unknown"
        
        # Generate distractors (incorrect options)
        distractors = ["せい", "こう", "どう", "しん", "たい", "かん", "よう", "りょう"]
        options = [correct_answer]
        
        while len(options) < 4:
            distractor = random.choice(distractors)
            if distractor not in options and distractor != correct_answer:
                options.append(distractor)
        
        random.shuffle(options)
        correct_index = options.index(correct_answer)
        
        return {
            "id": question_id,
            "type": "kanji_reading",
            "question": f"What is the reading of this kanji: {kanji['character']}?",
            "kanji": kanji["character"],
            "options": options,
            "correct_answer": correct_index,
            "explanation": f"The kanji {kanji['character']} has readings: {', '.join(correct_readings)}",
            "meanings": kanji.get("meanings", []),
            "stroke_count": kanji.get("stroke_count", 0)
        }
    
    def _create_kanji_meaning_question(self, kanji: Dict, question_id: int) -> Dict[str, Any]:
        """Create a kanji meaning question"""
        correct_meanings = kanji.get("meanings", [])
        correct_answer = random.choice(correct_meanings) if correct_meanings else "unknown"
        
        # Generate distractors
        distractors = ["water", "fire", "earth", "wind", "light", "dark", "big", "small", "old", "new"]
        options = [correct_answer]
        
        while len(options) < 4:
            distractor = random.choice(distractors)
            if distractor not in options and distractor not in correct_meanings:
                options.append(distractor)
        
        random.shuffle(options)
        correct_index = options.index(correct_answer)
        
        return {
            "id": question_id,
            "type": "kanji_meaning",
            "question": f"What does this kanji mean: {kanji['character']}?",
            "kanji": kanji["character"],
            "options": options,
            "correct_answer": correct_index,
            "explanation": f"The kanji {kanji['character']} means: {', '.join(correct_meanings)}",
            "readings": kanji.get("onyomi", []) + kanji.get("kunyomi", []),
            "stroke_count": kanji.get("stroke_count", 0)
        }
    
    def _calculate_question_difficulty(self, item: Dict, base_difficulty: DifficultyLevel) -> float:
        """Calculate question difficulty score"""
        base_score = item.get("difficulty_rating", 5.0)
        multiplier = self.difficulty_multipliers[base_difficulty]
        return base_score * multiplier
    
    def _calculate_user_stats(self, sessions: List[JLPTPracticeSession]) -> Dict[str, Any]:
        """Calculate user performance statistics"""
        if not sessions:
            return {"sessions": 0, "average_score": 0, "total_time": 0}
        
        total_score = sum(s.completion_percentage for s in sessions)
        total_time = sum(s.time_spent_seconds for s in sessions)
        
        by_type = {}
        for session in sessions:
            session_type = session.question_type.value
            if session_type not in by_type:
                by_type[session_type] = {"count": 0, "total_score": 0}
            by_type[session_type]["count"] += 1
            by_type[session_type]["total_score"] += session.completion_percentage
        
        # Calculate averages by type
        for session_type in by_type:
            by_type[session_type]["average_score"] = by_type[session_type]["total_score"] / by_type[session_type]["count"]
        
        return {
            "sessions": len(sessions),
            "average_score": total_score / len(sessions),
            "total_time_hours": total_time / 3600,
            "by_type": by_type
        }
    
    async def _update_user_progress(
        self, 
        user_id: int, 
        quiz_data: Dict, 
        score: float, 
        db: Session
    ):
        """Update user's progress based on quiz results"""
        try:
            progress = db.query(JLPTProgress).filter(
                JLPTProgress.user_id == user_id
            ).first()
            
            if not progress:
                return
            
            # Update specific progress based on quiz type
            quiz_type = quiz_data["type"]
            level = quiz_data["level"]
            
            if quiz_type == "grammar":
                if not progress.grammar_progress:
                    progress.grammar_progress = {}
                progress.grammar_progress[level] = {
                    "completed_lessons": progress.grammar_progress.get(level, {}).get("completed_lessons", 0) + 1,
                    "average_score": score,
                    "last_updated": datetime.now().isoformat()
                }
            elif quiz_type == "kanji":
                if not progress.kanji_progress:
                    progress.kanji_progress = {}
                progress.kanji_progress[level] = {
                    "completed_lessons": progress.kanji_progress.get(level, {}).get("completed_lessons", 0) + 1,
                    "average_score": score,
                    "last_updated": datetime.now().isoformat()
                }
            
            # Update overall stats
            progress.last_study_date = datetime.now()
            
            db.commit()
            
        except Exception as e:
            logger.error(f"Error updating user progress: {e}")
    
    def _generate_recommendations(self, results: List[Dict], quiz_data: Dict) -> List[str]:
        """Generate study recommendations based on quiz results"""
        recommendations = []
        
        # Analyze performance
        correct_count = sum(1 for r in results if r["is_correct"])
        total_count = len(results)
        accuracy = correct_count / total_count if total_count > 0 else 0
        
        if accuracy < 0.6:
            recommendations.append("Focus on reviewing the basics before moving to advanced topics")
            recommendations.append("Practice more frequently with shorter sessions")
        elif accuracy < 0.8:
            recommendations.append("Good progress! Review the questions you got wrong")
            recommendations.append("Try some practice exercises for weak areas")
        else:
            recommendations.append("Excellent work! You're ready for more challenging material")
            recommendations.append("Consider moving to the next difficulty level")
        
        return recommendations
    
    def _suggest_next_steps(self, score: float, level: str) -> List[str]:
        """Suggest next steps based on performance"""
        if score >= 90:
            return [
                f"Excellent! Try {level} listening practice",
                "Consider advancing to the next level",
                "Review advanced grammar patterns"
            ]
        elif score >= 75:
            return [
                "Good work! Focus on weak areas",
                "Practice with real Japanese content",
                "Review incorrect answers"
            ]
        else:
            return [
                "Review the basic concepts",
                "Practice with easier materials first",
                "Focus on one topic at a time"
            ]
    
    def _generate_study_recommendations(self, progress: Dict, stats: Dict) -> List[str]:
        """Generate personalized study recommendations"""
        recommendations = []
        
        avg_score = stats.get("average_score", 0)
        
        if avg_score < 70:
            recommendations.append("Focus on fundamentals - spend more time on basics")
            recommendations.append("Use spaced repetition for better retention")
        
        if stats.get("sessions", 0) < 5:
            recommendations.append("Try to practice more regularly - consistency is key")
        
        recommendations.append("Mix different types of practice (grammar, kanji, listening)")
        recommendations.append("Set aside time for review of previous lessons")
        
        return recommendations
    
    def _generate_weekly_schedule(
        self, 
        level: JLPTLevel, 
        daily_minutes: int, 
        distribution: Dict
    ) -> Dict[str, Any]:
        """Generate a weekly study schedule"""
        schedule = {}
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        
        activities = ["grammar", "kanji", "vocabulary", "listening"]
        
        for i, day in enumerate(days):
            activity = activities[i % len(activities)]
            schedule[day] = {
                "focus": activity,
                "duration_minutes": daily_minutes,
                "topics": self._get_daily_topics(level, activity)
            }
        
        return schedule
    
    def _get_daily_topics(self, level: JLPTLevel, activity: str) -> List[str]:
        """Get suggested topics for a day's study"""
        topic_map = {
            "grammar": {
                "N5": ["です/だ", "ている", "た form", "particles は・が・を"],
                "N4": ["てform usage", "conditional forms", "potential form", "giving/receiving"],
                "N3": ["passive voice", "causative form", "keigo basics", "advanced particles"],
                "N2": ["grammar patterns", "formal expressions", "nuanced particles", "advanced keigo"],
                "N1": ["literary expressions", "classical grammar", "specialized vocabulary", "complex syntax"]
            },
            "kanji": {
                "N5": ["basic kanji 1-50", "radicals", "stroke order", "basic compounds"],
                "N4": ["intermediate kanji", "kanji combinations", "readings practice", "meaning recognition"],
                "N3": ["advanced kanji", "multiple readings", "context usage", "compound words"],
                "N2": ["complex kanji", "rare readings", "formal writing", "specialized terms"],
                "N1": ["scholarly kanji", "literary usage", "historical forms", "technical terms"]
            },
            "vocabulary": {
                "N5": ["daily life words", "family terms", "basic adjectives", "common verbs"],
                "N4": ["school/work terms", "hobbies", "travel vocabulary", "descriptive words"],
                "N3": ["abstract concepts", "social issues", "business terms", "academic vocabulary"],
                "N2": ["specialized fields", "formal language", "technical terms", "cultural concepts"],
                "N1": ["scholarly terms", "literary vocabulary", "historical language", "specialized domains"]
            },
            "listening": {
                "N5": ["basic conversations", "simple instructions", "daily announcements", "slow speech"],
                "N4": ["longer dialogues", "phone conversations", "public announcements", "normal speed"],
                "N3": ["news excerpts", "presentations", "academic lectures", "natural speed"],
                "N2": ["complex discussions", "formal speeches", "debates", "varied accents"],
                "N1": ["academic lectures", "professional presentations", "literary readings", "rapid speech"]
            }
        }
        
        level_str = level.value
        return topic_map.get(activity, {}).get(level_str, ["General practice"])
    
    def _generate_milestones(self, target_level: JLPTLevel) -> List[Dict[str, Any]]:
        """Generate study milestones for motivation"""
        milestones = [
            {"week": 4, "goal": "Complete basic grammar patterns", "reward": "Watch anime without subtitles for 10 minutes"},
            {"week": 8, "goal": "Learn 100 new kanji", "reward": "Read a Japanese children's book"},
            {"week": 12, "goal": "Pass practice test with 70%+ accuracy", "reward": "Have a conversation with a Japanese speaker"},
            {"week": 16, "goal": "Understand simple news articles", "reward": "Visit a Japanese restaurant and order in Japanese"},
            {"week": 20, "goal": "Complete all grammar for target level", "reward": "Take official JLPT practice test"},
            {"week": 24, "goal": "Ready for JLPT exam", "reward": "Register for official JLPT test!"}
        ]
        
        return milestones
    
    def _estimate_completion_time(self, level: JLPTLevel, daily_minutes: int) -> int:
        """Estimate weeks needed to complete level"""
        time_requirements = {
            JLPTLevel.N5: 150,  # hours
            JLPTLevel.N4: 300,
            JLPTLevel.N3: 450,
            JLPTLevel.N2: 600,
            JLPTLevel.N1: 900
        }
        
        total_hours = time_requirements.get(level, 300)
        hours_per_week = (daily_minutes * 7) / 60
        
        return int(total_hours / hours_per_week) if hours_per_week > 0 else 52


# Global service instance
jlpt_service = JLPTService() 