import openai
from typing import Dict, Any, Optional, List
import logging
import asyncio
import re
from app.core.config import settings

logger = logging.getLogger(__name__)

# Set OpenAI API key
openai.api_key = settings.OPENAI_API_KEY


class TranslationService:
    """Service for translating text and providing cultural context"""
    
    def __init__(self):
        self.client = openai.OpenAI(api_key=settings.OPENAI_API_KEY)
        self.context_keywords = self._load_context_keywords()
    
    def _load_context_keywords(self) -> Dict[str, List[str]]:
        """Load context detection keywords for different situations"""
        return {
            "shopping": [
                "店", "買い物", "レジ", "お金", "値段", "価格", "袋", "ポイント",
                "セール", "割引", "カード", "現金", "おつり", "レシート"
            ],
            "medical": [
                "病院", "医者", "薬", "痛い", "具合", "熱", "頭痛", "お腹",
                "診察", "薬局", "保険", "症状", "治療", "処方箋"
            ],
            "restaurant": [
                "レストラン", "食べ物", "飲み物", "メニュー", "注文", "お箸",
                "おいしい", "辛い", "甘い", "お会計", "アレルギー", "ビール"
            ],
            "office": [
                "会社", "仕事", "会議", "書類", "メール", "電話", "上司",
                "同僚", "プロジェクト", "締切", "残業", "休憩"
            ],
            "transportation": [
                "電車", "バス", "タクシー", "駅", "切符", "運賃", "乗り換え",
                "終電", "遅延", "改札", "ホーム", "空港"
            ],
            "accommodation": [
                "ホテル", "チェックイン", "チェックアウト", "部屋", "鍵",
                "朝食", "WiFi", "エアコン", "タオル", "予約"
            ],
            "emergency": [
                "助けて", "緊急", "警察", "消防", "救急車", "事故", "怪我",
                "盗難", "地震", "火事", "危険"
            ]
        }
    
    async def translate_text(
        self,
        text: str,
        source_language: str = "ja",
        target_language: str = "en",
        include_cultural_tips: bool = True
    ) -> Dict[str, Any]:
        """
        Translate text and provide cultural context
        
        Args:
            text: Text to translate
            source_language: Source language code
            target_language: Target language code
            include_cultural_tips: Whether to include cultural tips
            
        Returns:
            Dictionary containing translation and cultural information
        """
        try:
            # Detect context
            detected_context = self._detect_context(text)
            
            # Create translation prompt
            translation_prompt = self._create_translation_prompt(
                text, source_language, target_language, detected_context
            )
            
            # Get translation from OpenAI
            response = await self._call_openai_api(translation_prompt)
            
            # Parse response
            result = self._parse_translation_response(response)
            
            # Add cultural tips if requested
            if include_cultural_tips and detected_context:
                cultural_tip = await self._get_cultural_tip(text, detected_context)
                result["cultural_tip"] = cultural_tip
                result["cultural_tip_category"] = detected_context
            
            result["detected_context"] = detected_context
            
            return result
            
        except Exception as e:
            logger.error(f"Translation failed: {e}")
            raise
    
    def _detect_context(self, text: str) -> Optional[str]:
        """Detect the context/situation based on keywords"""
        text_lower = text.lower()
        
        context_scores = {}
        for context, keywords in self.context_keywords.items():
            score = 0
            for keyword in keywords:
                if keyword in text:
                    score += 1
            if score > 0:
                context_scores[context] = score / len(keywords)
        
        if context_scores:
            # Return context with highest score if above threshold
            best_context = max(context_scores, key=context_scores.get)
            if context_scores[best_context] >= settings.CONTEXT_DETECTION_THRESHOLD:
                return best_context
        
        return None
    
    def _create_translation_prompt(
        self,
        text: str,
        source_lang: str,
        target_lang: str,
        context: Optional[str] = None
    ) -> str:
        """Create a prompt for translation"""
        
        lang_names = {
            "ja": "Japanese",
            "en": "English",
            "es": "Spanish",
            "fr": "French",
            "de": "German",
            "ko": "Korean",
            "zh": "Chinese",
            "pt": "Portuguese",
            "ne": "Nepali",
            "vi": "Vietnamese"
        }
        
        source_name = lang_names.get(source_lang, source_lang)
        target_name = lang_names.get(target_lang, target_lang)
        
        prompt = f"""
You are a professional translator specializing in {source_name} to {target_name} translation.
Please translate the following text accurately while preserving the original meaning and tone.

Text to translate: "{text}"

Instructions:
1. Provide a natural, accurate translation
2. Maintain the original tone (formal/informal)
3. Consider cultural nuances
4. If the text contains colloquialisms or slang, provide both literal and natural translations

"""
        
        if context:
            prompt += f"""
5. Context: This appears to be in a {context} setting. Please consider this context in your translation.
"""
        
        prompt += """
Please respond in JSON format:
{
    "translation": "your translation here",
    "alternative_translation": "alternative if applicable",
    "tone": "formal/informal/casual",
    "confidence": 0.95,
    "notes": "any important translation notes"
}
"""
        
        return prompt
    
    async def _call_openai_api(self, prompt: str) -> str:
        """Call OpenAI API for translation"""
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a professional translator."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=500
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            logger.error(f"OpenAI API call failed: {e}")
            raise
    
    def _parse_translation_response(self, response: str) -> Dict[str, Any]:
        """Parse the OpenAI response"""
        try:
            # Try to extract JSON from response
            import json
            
            # Find JSON in the response
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                json_str = json_match.group()
                parsed = json.loads(json_str)
                return {
                    "translated_text": parsed.get("translation", ""),
                    "alternative_translation": parsed.get("alternative_translation"),
                    "tone": parsed.get("tone", "neutral"),
                    "confidence": parsed.get("confidence", 0.8),
                    "notes": parsed.get("notes", "")
                }
            else:
                # Fallback: use the entire response as translation
                return {
                    "translated_text": response.strip(),
                    "confidence": 0.7,
                    "tone": "neutral"
                }
                
        except Exception as e:
            logger.error(f"Failed to parse translation response: {e}")
            return {
                "translated_text": response.strip(),
                "confidence": 0.5,
                "tone": "neutral"
            }
    
    async def _get_cultural_tip(self, text: str, context: str) -> str:
        """Get cultural tip based on context"""
        cultural_prompts = {
            "shopping": "Provide a helpful tip about shopping etiquette in Japan",
            "medical": "Provide a helpful tip about visiting doctors or hospitals in Japan",
            "restaurant": "Provide a helpful tip about dining etiquette in Japan",
            "office": "Provide a helpful tip about workplace culture in Japan",
            "transportation": "Provide a helpful tip about using public transportation in Japan",
            "accommodation": "Provide a helpful tip about hotel etiquette in Japan",
            "emergency": "Provide important information about emergency procedures in Japan"
        }
        
        prompt = f"""
Based on this Japanese text: "{text}"
Context: {context}

{cultural_prompts.get(context, 'Provide a helpful cultural tip about Japan')}

Keep the tip concise (1-2 sentences) and practical for foreign students.
"""
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a cultural advisor for foreign students in Japan."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.5,
                max_tokens=100
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            logger.error(f"Cultural tip generation failed: {e}")
            return ""
    
    async def batch_translate(
        self,
        texts: List[str],
        source_language: str = "ja",
        target_language: str = "en"
    ) -> List[Dict[str, Any]]:
        """Translate multiple texts concurrently"""
        tasks = [
            self.translate_text(text, source_language, target_language)
            for text in texts
        ]
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        processed_results = []
        for i, result in enumerate(results):
            if isinstance(result, Exception):
                logger.error(f"Translation failed for text {i}: {result}")
                processed_results.append({
                    "translated_text": f"Translation failed: {str(result)}",
                    "confidence": 0.0,
                    "error": str(result)
                })
            else:
                processed_results.append(result)
        
        return processed_results


# Global instance
translation_service = TranslationService() 