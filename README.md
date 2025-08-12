# Language Barrier - Real-time Japanese Translation System

An AI-powered real-time translation system designed for foreign students in Japan, featuring IoT wearable integration and context-aware cultural tips.

## 🎯 Problem Statement

Foreign students in Japan face frequent language barriers in everyday situations:
- Convenience stores, hospitals, city offices, part-time jobs
- Real-time spoken Japanese is difficult due to speed, accent, and vocabulary
- Existing translation apps require manual input and lack context awareness
- Need for hands-free, real-time assistant for natural conversations

## 🚀 Solution

Real-time AI translation system with:
- **IoT Hardware**: Wearable microphone/device for hands-free operation
- **AI Components**: Speech recognition, translation, and context detection
- **Web App**: Real-time display, conversation history, and phrase bank
- **Cultural Tips**: Context-aware suggestions for Japanese customs

## 🎯 Target Users

- **Primary**: Foreign students in Japan (daily life, classes, part-time jobs)
- **Secondary**: Non-Japanese residents, short-term visitors

## ✨ Key Features

### IoT Hardware
- Wearable device (small mic/earbud) or smartphone integration
- Noise cancellation for busy environments
- Wi-Fi connectivity for real-time processing

### AI Components
- **Speech Recognition**: Japanese speech-to-text using OpenAI Whisper
- **Machine Translation**: Japanese ↔ multiple languages (English, Nepali, Vietnamese)
- **Context Detection**: Situation recognition (shopping, hospital, office)
- **Cultural Tips**: Polite phrases and customs based on context

### Web Application
- **Real-time Display**: Live translation with timestamps
- **Conversation History**: Searchable past translations
- **Phrase Bank**: Top 20 daily phrases + custom vocabulary
- **Speech Playback**: Pronunciation practice
- **Multi-language Support**: Switch between languages

## 🛠️ Tech Stack

### Backend
- **Framework**: FastAPI (Python)
- **Database**: PostgreSQL
- **Real-time**: WebSockets + Redis
- **AI Models**: OpenAI Whisper, GPT, Custom NLP

### Frontend
- **Framework**: React.js
- **Styling**: Tailwind CSS
- **State Management**: Context API
- **Real-time**: WebSocket client

### IoT/Hardware
- **Option 1**: Raspberry Pi Zero W + USB microphone
- **Option 2**: Smartphone microphone integration
- **Audio**: PyAudio, WebRTC VAD

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Node.js 16+
- PostgreSQL
- Redis (optional, for real-time features)

### Installation

1. **Clone and setup backend**:
```bash
git clone <repository>
cd language-barrier
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

2. **Environment setup**:
```bash
cp .env.example .env
# Edit .env with your API keys and database config
```

3. **Database setup**:
```bash
alembic upgrade head
```

4. **Start backend**:
```bash
uvicorn app.main:app --reload --port 8000
```

5. **Setup frontend**:
```bash
cd frontend
npm install
npm start
```

### Configuration

Create `.env` file with:
```env
# Database
DATABASE_URL=postgresql://user:password@localhost/language_barrier

# OpenAI
OPENAI_API_KEY=your_openai_api_key

# Redis (optional)
REDIS_URL=redis://localhost:6379

# CORS
ALLOWED_ORIGINS=http://localhost:3000
```

## 📋 MVP Features

✅ **Core Translation**
- Real-time Japanese → English translation
- IoT microphone integration
- Web app display with timestamps

✅ **History & Search**
- Save all translations
- Search past conversations
- Export conversation logs

✅ **Phrase Bank**
- Top 20 daily life phrases
- Custom vocabulary addition
- Quick phrase access

## 🔮 Future Extensions

- **Offline Mode**: Emergency translation without internet
- **Bidirectional**: Native language → Japanese
- **Voice Synthesis**: Speak Japanese phrases for user
- **Wearable Integration**: Bluetooth earbuds
- **Advanced Context**: AI-powered situation detection
- **Learning Mode**: Vocabulary building and practice

## 📊 Success Metrics

- **Accuracy**: ≥ 85% translation accuracy
- **Speed**: ≤ 2 seconds average translation delay
- **User Satisfaction**: 70%+ users report improved communication

## 🏗️ Project Structure

```
language-barrier/
├── app/                    # FastAPI backend
│   ├── api/               # API endpoints
│   ├── core/              # Core settings and config
│   ├── models/            # Database models
│   ├── services/          # Business logic
│   └── main.py           # FastAPI app
├── frontend/              # React frontend
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── services/     # API client
│   │   └── utils/        # Utilities
├── iot/                   # IoT device code
│   ├── raspberry_pi/     # Raspberry Pi client
│   └── smartphone/       # Mobile app integration
├── docs/                  # Documentation
├── tests/                 # Test files
└── requirements.txt       # Python dependencies
```

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📝 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

## 👥 Team

**Created by Praja Rosan**

Built for foreign students in Japan who face daily language barriers.

---

**Note**: This system is designed to be free and uses cost-effective deployment solutions to ensure accessibility for students. 